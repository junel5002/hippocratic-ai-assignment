# Hippocratic AI Coding Assignment

## Overview
This project builds a multi-step LLM-powered system to generate high-quality bedtime stories for children aged 5–10.

Instead of relying on a single prompt, the system uses a **generation → evaluation → improvement pipeline** to ensure stories are engaging, age-appropriate, and well-structured.

---

## Problem Approach

A basic LLM call can generate a story, but it may lack:
- Consistency
- Age-appropriate language
- Strong structure or moral clarity

To address this, I designed a system with:
1. **Controlled generation**
2. **Structured evaluation**
3. **Feedback-driven refinement**

This ensures higher quality outputs and demonstrates a more production-ready workflow.

---

## System Architecture

The system consists of three main components:

### 1. Story Generator (LLM)
- Generates a bedtime story based on user input
- Uses structured prompting to enforce:
  - Simple language
  - Friendly tone
  - Clear narrative structure
  - Positive moral lesson

---

### 2. LLM Judge (Evaluator)
- Evaluates the generated story across:
  - Age appropriateness
  - Clarity and simplicity
  - Creativity and engagement
  - Positive messaging
  - Story structure

- Returns:
  - A numerical score
  - Strengths
  - Weaknesses
  - Suggestions

---

### 3. Improvement Loop
- If the story score is below a threshold (e.g., 8/10):
  - The system regenerates the story using feedback
- Ensures continuous refinement and better output quality

---

## System Flow

[User Input]
    |
    v
[Story Generator (LLM)]
    |
    v
[Generated Story]
    |
    v
[LLM Judge (Evaluation)]
    |
    v
[Feedback + Score]
    |
    +---- If Score < 8 ----> [Improvement Prompt (LLM)]
    |   |
    |   v
    |    [Improved Story]
    |   |
    +------------------------------+
    |
    v
    [Final Output]

    
---

## Key Features

- Age-appropriate storytelling for children (5–10 years)
- Structured narrative (beginning, middle, end)
- Positive and educational moral lessons
- LLM-based evaluation and scoring system
- Automated refinement loop based on feedback
- Clean and modular code structure

---

## Prompting Strategy

The system uses three specialized prompts:

### Story Prompt
Controls:
- Tone
- Complexity
- Safety
- Narrative structure

---

### Judge Prompt
Provides structured evaluation:
- Score (X/10)
- Strengths
- Weaknesses
- Suggestions

---

### Improvement Prompt
Uses feedback to:
- Simplify language
- Improve engagement
- Strengthen moral clarity
- Refine structure

---

## How to Run

### 1. Set your API key (Windows CMD)

```cmd
set OPENAI_API_KEY=your_api_key_here

#Install dependencies
pip install openai==0.28

#Run the program
python main.py

#example usage:

What kind of story do you want to hear?
> A shy dragon learning to make friends