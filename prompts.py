def get_story_prompt(user_input: str) -> str:
    return f"""
You are a highly skilled children's storyteller.

Write a bedtime story for children aged 5–10.

Requirements:
- Use simple, clear, and easy-to-understand language
- Maintain a warm, friendly, and engaging tone
- Include a clear beginning, middle, and end
- Include a gentle and positive moral lesson
- Avoid any scary, harmful, or complex themes
- Keep the story imaginative but easy to follow
- Keep the length appropriate for a short bedtime story

Story idea:
{user_input}

Return ONLY the story.
"""


def get_judge_prompt(story: str) -> str:
    return f"""
You are a strict and structured evaluator of children's bedtime stories.

Evaluate the story based on the following criteria:
- Age appropriateness (5–10)
- Clarity and simplicity
- Creativity and engagement
- Positive message
- Story structure (beginning, middle, end)

Story:
{story}

Respond EXACTLY in this format:

Score: X/10

Strengths:
- ...

Weaknesses:
- ...

Suggestions:
- ...
"""


def get_improve_prompt(story: str, feedback: str) -> str:
    return f"""
You are an expert children's storyteller improving a story based on feedback.

Original Story:
{story}

Feedback:
{feedback}

Improve the story with the following goals:
- Make the language simpler and clearer
- Make it more engaging and fun
- Strengthen the positive moral lesson
- Improve flow and structure
- Ensure it is fully appropriate for ages 5–10

Return ONLY the improved story.
"""