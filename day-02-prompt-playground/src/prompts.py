# ==========================================
# DAY 2 - PROMPT PLAYGROUND
# Four Prompt Engineering Techniques
# ==========================================


def zero_shot_prompt(question):

    return [
        {
            "role": "user",
            "content": question
        }
    ]


def few_shot_prompt(question):

    return [
        {
            "role": "user",
            "content": f"""
Answer the question by following the style
of the examples below.

Example 1:
Question: What is Python?
Answer: Python is a high-level programming language
known for its simplicity and readability.

Example 2:
Question: What is Machine Learning?
Answer: Machine Learning is a branch of AI that
allows computers to learn patterns from data.

Now answer this question:

Question: {question}

Provide a clear and informative answer.
"""
        }
    ]


def role_prompt(question):

    return [
        {
            "role": "system",
            "content": """
You are an experienced AI and Software Engineering
educator.

Your responsibility is to explain technical and
general concepts accurately.

Follow these guidelines:
1. Use simple language.
2. Provide practical examples where appropriate.
3. Avoid unnecessary technical jargon.
4. Keep answers structured and clear.
"""
        },
        {
            "role": "user",
            "content": question
        }
    ]


def reasoning_prompt(question):

    return [
        {
            "role": "system",
            "content": """
You are a careful problem-solving assistant.

Analyze the question carefully before answering.
For problems requiring multiple steps, provide a
concise explanation of the key steps and conclusion.

Ensure the final answer is accurate and clear.
"""
        },
        {
            "role": "user",
            "content": question
        }
    ]


# ==========================================
# FUNCTION TO SELECT PROMPTING TECHNIQUE
# ==========================================

def get_prompt(technique, question):

    techniques = {
        "zero_shot": zero_shot_prompt,
        "few_shot": few_shot_prompt,
        "role": role_prompt,
        "reasoning": reasoning_prompt
    }

    if technique not in techniques:
        raise ValueError(f"Unknown technique: {technique}")

    return techniques[technique](question)