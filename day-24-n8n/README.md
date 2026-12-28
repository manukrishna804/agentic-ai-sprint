# 🎙️ VoiceForge AI – Automated Text-to-Podcast Generator

**Transform any text or article into an engaging podcast conversation using AI.**

VoiceForge AI is an automated podcast generation workflow built with **n8n, Groq, and ElevenLabs**. It takes user-provided text, converts it into a natural two-host podcast script, generates speech, and delivers the final audio directly through Telegram.

## 🚀 Project Overview

Creating podcast content usually involves writing scripts, recording voices, and editing audio. VoiceForge AI automates this process through an AI-powered workflow.

Simply submit text through a form, and the system handles the rest — from script generation to audio delivery.

## ⚙️ How It Works

```text
       User Input
           |
           ▼
    n8n Form Trigger
           |
           ▼
   Groq LLM Integration
           |
           ▼
   Podcast Script Generation
           |
           ▼
    ElevenLabs TTS API
           |
           ▼
      MP3 Generation
           |
           ▼
    Telegram Delivery
           |
           ▼
      🎧 Podcast
```

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| n8n | Workflow automation and orchestration |
| Groq API | AI-powered podcast script generation |
| ElevenLabs | Text-to-speech conversion |
| Telegram Bot API | Automated audio delivery |
| JSON | API request and workflow configuration |

## ✨ Key Features

- **Text-to-Podcast:** Converts user-provided text or articles into podcast conversations.
- **AI Script Generation:** Uses Groq LLM to create engaging dialogue between two hosts.
- **AI Voice Generation:** Converts generated scripts into realistic speech using ElevenLabs.
- **Automated Audio Delivery:** Sends the generated MP3 directly to Telegram.
- **End-to-End Automation:** Connects the complete process into a single n8n workflow.

## 📂 Repository Structure

```text
VoiceForge-AI/
│
├── workflow/
│   └── voiceforge-ai-workflow.json
│
├── screenshots/
│   ├── workflow-overview.png
│   ├── form-submission.png
│   └── telegram-audio.png
│
├── README.md
└── .gitignore
```

## 🔧 Setup and Configuration

### Prerequisites

- n8n instance (cloud or self-hosted)
- Groq API key
- ElevenLabs API key
- Telegram Bot Token

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/manukrishna804/agentic-ai-sprint.git
cd VoiceForge-AI
```

**2. Import the workflow into n8n**

- Open your n8n dashboard.
- Import `workflow/voiceforge-ai-workflow.json`.
- Configure the required API credentials.

**3. Configure API credentials**

Set up the following credentials in n8n:

- Groq API authorization
- ElevenLabs API key
- Telegram Bot Token

**4. Activate the workflow**

Publish the workflow and open its production form URL.

**5. Generate your podcast**

Submit any text or topic through the form and receive the generated podcast audio through Telegram.

## 📸 Workflow Screenshots

Add your project screenshots here:

### n8n Workflow
![Workflow Overview](screenshots/workflow-overview.png)

### Form Submission
![Form Submission](screenshots/form-submission.png)

### Generated Podcast on Telegram
![Telegram Audio](screenshots/telegram-audio.png)

## 🔐 Security

- API keys and bot tokens are stored in n8n credentials.
- Never commit API keys, tokens, or other sensitive information.
- Remove any exposed credentials from exported workflow JSON before uploading.

## 🎯 What I Learned

- Building end-to-end AI automation workflows using n8n.
- Integrating LLM APIs with HTTP Request nodes.
- Generating conversational content using Groq.
- Implementing text-to-speech using ElevenLabs.
- Handling binary audio data and delivering MP3 files through Telegram.
- Connecting multiple APIs into a practical automated application.

## 🔮 Future Improvements

- Support multiple languages and voice options.
- Add podcast duration and style customization.
- Introduce background music and audio enhancement.
- Support direct MP3 downloads.
- Add multiple podcast formats and speaking styles.

## 👨‍💻 Author

**Manu Krishna C K**

B.Tech Information Technology | AI/ML & Agentic AI Enthusiast

- GitHub: [@manukrishna804](https://github.com/manukrishna804)
- Portfolio: [My Portfolio](https://manu-s-dev-portfolio-97ov.vercel.app/)
- LinkedIn: [Manu Krishna](https://www.linkedin.com/in/manukrishna-c-k/)

---

⭐ If you find this project interesting, consider giving it a star!