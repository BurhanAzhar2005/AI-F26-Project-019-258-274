# Project Title

Gym Workout Split Agent 

## Team

| Name        | Roll Number        | GitHub                        |
| ----------- | ------------------ | ----------------------------- |
|Abdullah Khalil| |24014119-019|   |[https://github.com/abdi05k-netizen]|
|BURHAN Azhar|    |24014119-258|   |[https://github.com/BurhanAzhar2005]
|Aakash Waseem|   |24014119-274|   |[https://github.com/aakashjutt746-commits]

## Idea

**One sentence:** [make gym workout splits]

**Who uses it and why:** [person who wants to focus on workout.when they dont know splits, and basics]

## Agent Design

**What it perceives (input):**Collects the user's age, height, weight, fitness experience level (beginner, intermediate, advanced), available workout days per week, equipment access (full gym or home dumbbells/bodyweight), and primary training goal (muscle hypertrophy, strength training, or general fitness), along with a local JSON/CSV exercise catalog.

**How it decides:** Uses rule-based Python calculations to compute BMI, map available days per week to an optimal split structure (Full Body for 2–3 days, Upper/Lower for 4 days, or Push/Pull/Legs for 5–6 days), and set target rep/set ranges based on the user's goal (3–6 reps with heavy compounds for strength vs. 8–12 reps for hypertrophy), then passes these constraints to an LLM via OpenRouter to select specific exercises and progressive overload guidelines.

**What it does (output / action):**  Generates a complete day-by-day workout schedule with exercises, sets, reps, and rest times, displays it cleanly in the terminal, and saves the personalized plan to a local Markdown file (e.g., workout_plan.md) for tracking.

## Diagram

```mermaid
flowchart TD
    A([Start: User Launches Agent]) --> B[/Perceive: Collect Age, Height, Weight, Goal, Days/Week & Equipment/]
    B --> C[Load Local Exercise Catalog & Split Rules]
    C --> D[Decide: Compute Metrics & Select Split Structure]
    D --> E{Primary Goal?}
    E -->|Muscle Hypertrophy| F[Set Moderate Weight, 8-12 Reps, 3-4 Sets]
    E -->|Strength Training| G[Set Heavy Compound Focus, 3-6 Reps, 4-5 Sets]
    E -->|General Fitness| H[Set Balanced Tempo, 12-15 Reps, 3 Sets]
    F --> I[LLM Generates Tailored Exercise Selection & Progression Rules]
    G --> I
    H --> I
    I --> J[/Act: Display Split & Save workout_plan.md File/]
    J --> K([End])
```

## Tools / Tech Stack
- **Language:** Plain Python 3 scripts run locally on the user's machine.
- **Libraries:** `requests` (for API calls), `pandas` / `json` (for managing user profiles, exercise catalogs, and workout schedules), and `python-dotenv` (to load API keys from a local `.env` file).
- **AI / External API:** OpenRouter API (or a local LLM endpoint) paired with deterministic Python split/rep/set rules.
- **Collaboration & Docs:** Git, GitHub, Markdown (`PROPOSAL.md`), and Mermaid for the agent flowchart.

## Plan
1. **Setup & Secrets Hygiene:** Create `requirements.txt`, `.env.example`, and `.gitignore` (ensuring `.env` is ignored so no API keys or private details are ever committed).
2. **Perceive & Local Data:** Build input prompts/validation for age, height, weight, experience level, available days/week, equipment, and goal (muscle hypertrophy vs. strength training), plus a local exercise/split dataset.
3. **Decide & Act:** Implement deterministic split/rep/set logic + LLM exercise selection and progression rules, outputting a structured split and saving it to a local file (e.g., `workout_plan.md`).
4. **Testing:** Document run commands and test on a fresh clone.

## Risks & Mitigations
- **API Key Leakage or Missing Key:** Keep keys strictly in `.env`, add `.env` to `.gitignore`, commit `.env.example`, and fail with a clear setup message if a key is missing.
- **Unsafe or Inconsistent Workout Suggestions:** Enforce split structure, sets, and rep ranges with deterministic Python rules first, and include a note to adjust weights safely and consult a qualified coach or physician for injuries or medical conditions.
- **Invalid Inputs or API/Network Errors:** Validate user inputs before making API calls and handle API rate limits, timeouts, or errors gracefully.
-