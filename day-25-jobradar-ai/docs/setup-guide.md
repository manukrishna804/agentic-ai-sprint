# JobRadar AI — Setup Guide

This guide explains how to configure and run the Day 25 JobRadar AI n8n workflow.

## 1. Prerequisites

You need:

- An n8n instance (self-hosted or n8n Cloud).
- A Telegram account.
- A Telegram bot created through Telegram's official BotFather.
- An Adzuna developer account with an application ID and application key.
- The exported workflow JSON from this repository.

## 2. Create a Telegram bot

1. Open Telegram and search for **BotFather**.
2. Start a conversation and use `/newbot`.
3. Follow the prompts to choose a display name and username.
4. Copy the bot token provided by BotFather.
5. Keep the token private. Do not paste it into source code or commit it to GitHub.

In n8n:

1. Open **Credentials**.
2. Create the credential type required by the Telegram Trigger / Telegram node (Telegram API).
3. Paste the bot token into the credential securely.
4. Save the credential.
5. Select this credential in both the **Telegram Trigger** and **Telegram - Send Message** nodes.

Start a chat with your bot and send `/start` if needed.

## 3. Get Adzuna API credentials

1. Visit the Adzuna developer website: https://developer.adzuna.com/
2. Register or sign in.
3. Create an application and obtain its `app_id` and `app_key`.
4. Keep both values private.

Do not place real credentials in the workflow JSON, README, screenshots, or any committed file. Configure them directly in n8n or use a supported secure credential mechanism.

## 4. Import the n8n workflow

1. Open your n8n instance.
2. Go to **Workflows**.
3. Choose **Import from File** (or the equivalent import option in your n8n version).
4. Select `workflow/jobradar-ai-workflow.json`.
5. Open the imported workflow.
6. Re-select or create the Telegram credential in the Telegram nodes.
7. Configure the Adzuna HTTP Request node with your own API credentials.
8. Save the workflow.

Node labels and menu names can vary slightly by n8n version.

## 5. Configure the Adzuna HTTP Request node

Open **Search Jobs - Adzuna** and configure:

**Request**

```text
Method: GET
URL: https://api.adzuna.com/v1/api/jobs/in/search/1
```

**Query parameters**

| Name | Value |
|---|---|
| `app_id` | Your Adzuna application ID |
| `app_key` | Your Adzuna application key |
| `what` | `{{ $('Extract Search Parameters').item.json.role }}` |
| `where` | `{{ $('Extract Search Parameters').item.json.location }}` |
| `results_per_page` | `50` |
| `sort_by` | `date` |
| `max_days_old` | `90` |

The `max_days_old` value should be `90` so the Code node can apply its own 30-day exact-match and 90-day broader-alternative rules.

If your imported workflow already contains these expressions, verify them rather than creating duplicate parameters.

## 6. Verify search parameter extraction

The workflow expects a Telegram message in this format:

```text
Role, Work Mode, Location
```

Examples:

```text
Python Developer, Any, Kochi
AI Engineer Intern, Remote, India
Backend Developer, Onsite, Bengaluru
```

The **Extract Search Parameters** node should produce these fields:

| Field | Example |
|---|---|
| `role` | `Python Developer` |
| `work_mode` | `Any` |
| `location` | `Kochi` |
| `telegram_id` | Telegram chat ID from the incoming message |

Make sure the split order is **role, work mode, location**. Do not send `Python Developer, Kochi, Any`, because the second and third values would be interpreted incorrectly.

## 7. Configure the Telegram Send Message node

Open **Telegram - Send Message** and verify:

| Field | Expression / setting |
|---|---|
| Chat ID | `{{ $json.telegram_id }}` |
| Text | `{{ $json.telegram_message }}` |
| Parse Mode | `HTML` |

The formatter creates HTML-formatted text and links, so the parse mode must be HTML.

## 8. Test the workflow

1. Save the workflow.
2. Activate it if you want the Telegram Trigger to listen continuously. For a manual test, use the appropriate test/listen mode in n8n.
3. Open Telegram and send one of the example search messages to your bot.
4. Open the latest n8n execution.
5. Inspect the nodes in order:
   - Telegram Trigger
   - Extract Search Parameters
   - Search Jobs - Adzuna
   - Filter & Rank Top 5 Jobs
   - Format Telegram Message
   - Telegram - Send Message
6. Confirm that the bot returns job listings and clickable application links.

### Suggested test cases

| Message | What to verify |
|---|---|
| `Python Developer, Any, Kochi` | Role and location parsing |
| `AI Engineer Intern, Remote, India` | Remote keyword detection |
| `Backend Developer, Onsite, Bengaluru` | Work-mode and location filtering |
| `Python Developer, Any, India` | Broader role search |

Results depend on current Adzuna API availability and the listings returned for each query. A search can legitimately return no suitable results.

## 9. Troubleshooting

### Telegram does not trigger the workflow

- Confirm that the workflow is active, or that the Telegram Trigger is in test/listen mode.
- Confirm the bot token credential is selected.
- Send a new message directly to the bot.
- Check the n8n execution history for trigger errors.

### Adzuna returns an authentication error

- Verify the `app_id` and `app_key`.
- Check that the query parameter names are exactly `app_id` and `app_key`.
- Do not share your credentials in screenshots or support messages.

### Adzuna returns no jobs

- Try a broader role or location.
- Verify `what` and `where` expressions.
- Check the HTTP Request node's actual response and status code.
- Remember that provider availability and search coverage can vary.

### Filter & Rank returns no jobs

- Inspect the Adzuna node output and confirm that it contains a `results` array.
- Inspect the Code node output and verify `total_jobs_received`, match scores, posting ages, and result type.
- Confirm that `max_days_old` is set to `90` if you want the 90-day fallback to work.

### Telegram message says zero jobs even though the ranking node returned jobs

- Confirm the **Format Telegram Message** node is set to **Run Once for All Items**.
- Verify it receives the output of **Filter & Rank Top 5 Jobs**.
- Confirm that the formatter filters job items using `job_url` and `no_jobs_found !== true`.
- Check that the Telegram node uses the formatter's `telegram_id` and `telegram_message`.

### Telegram displays HTML tags instead of formatting

- Set the Telegram Send Message node's Parse Mode to **HTML**.
- Ensure the formatter outputs valid HTML and escapes user/job text.

## 10. Security checklist

Before pushing the project to GitHub:

- Remove Telegram bot tokens from workflow exports.
- Remove Adzuna `app_id` and `app_key` values if they were embedded in node parameters.
- Check for authorization headers, cookies, webhook secrets, and personal chat IDs.
- Do not commit `.env` files or credential exports.
- Review screenshots for tokens, IDs, private messages, and account details.
- Use placeholders in documentation, for example `YOUR_ADZUNA_APP_ID` and `YOUR_ADZUNA_APP_KEY`.

## 11. Useful links

- n8n documentation: https://docs.n8n.io/
- Telegram Bot API: https://core.telegram.org/bots/api
- Telegram BotFather: https://t.me/BotFather
- Adzuna developer portal: https://developer.adzuna.com/
