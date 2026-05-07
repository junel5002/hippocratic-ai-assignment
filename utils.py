import os
import openai


def call_model(prompt: str, max_tokens=800, temperature=0.7) -> str:
    """
    Calls the OpenAI model with the given prompt and returns the response.
    """

    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise ValueError("OPENAI_API_KEY is not set. Please set it before running the program.")

    openai.api_key = api_key

    try:
        resp = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            stream=False,
            max_tokens=max_tokens,
            temperature=temperature,
        )

        return resp.choices[0].message["content"]

    except Exception as e:
        print("Error calling OpenAI API:", e)
        return "Sorry, something went wrong while generating the story."