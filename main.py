"""
If I had 2 more hours, I would:
- Add an interactive feedback loop allowing users to refine stories in real time
- Introduce story categories (adventure, animals, educational) for more tailored generation
- Implement multiple judge passes to ensure consistent story quality
- Add basic safety filtering to guarantee all outputs remain age-appropriate
"""

from utils import call_model
from prompts import get_story_prompt, get_judge_prompt, get_improve_prompt
import re


def extract_score(feedback: str) -> int:
    """
    Extracts the numerical score from judge feedback.
    Expected format: 'Score: X/10'
    """
    try:
        match = re.search(r"Score:\s*(\d+)", feedback)
        if match:
            return int(match.group(1))
    except:
        pass
    return 5  # fallback


def main():
    user_input = input("What kind of story do you want to hear? ")

    # Step 1: Generate Story
    story_prompt = get_story_prompt(user_input)
    story = call_model(story_prompt)

    print("\n=== Initial Story ===\n")
    print(story)

    # Step 2: Judge Story
    judge_prompt = get_judge_prompt(story)
    feedback = call_model(judge_prompt)

    print("\n=== Judge Feedback ===\n")
    print(feedback)

    score = extract_score(feedback)

    # Step 3: Improve if needed (decision-based logic)
    if score < 8:
        print("\nImproving story based on feedback...\n")

        improve_prompt = get_improve_prompt(story, feedback)
        improved_story = call_model(improve_prompt)

        print("\n=== Final Improved Story ===\n")
        print(improved_story)
    else:
        print("\n=== Final Story (No Improvement Needed) ===\n")
        print(story)


if __name__ == "__main__":
    main()