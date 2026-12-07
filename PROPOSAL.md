# Project Title

Gym Workout Split Agent 

## Team

| Name        | Roll Number        | GitHub                        |
| ----------- | ------------------ | ----------------------------- |
| Abdullah Khalil | 24014119-019| [ |https://github.com/abdi05k-netizen ]
BURHAN Azhar       24014119-258     https://github.com/BurhanAzhar2005
Aakash Waseem      24014119-274     https://github.com/aakashjutt746-commits

## Idea

**One sentence:** [make gym workout splits]

**Who uses it and why:** [person who wants to focus on worout.when they dont know splits]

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

## Tools and Libraries

| Need              | What we will use                        |
| ----------------- | --------------------------------------- |
| [Getting data]    | [e.g. requests, BeautifulSoup]          |
| [Processing]      | [e.g. Pandas, NumPy]                    |
| [Decision making] | [e.g. rules, a local model, OpenRouter] |
| [Output]          | [e.g. terminal, a file, Pygame window]  |

**How to run it:** [The exact commands someone would type after cloning, for example `pip install -r requirements.txt` then `python main.py`.]

## Constraints Check

- [ ] Runs from a Python script on a local computer
- [ ] Does not use n8n, Zapier, GitHub Actions or a hosting service
- [ ] Setup steps will be in the README and `requirements.txt` is included
- [ ] No API keys are committed (`.env` is in `.gitignore`, `.env.example` is included)
- [ ] Can be shown working in about five minutes

## Plan

| Milestone | Goal                                              | Owner    |
| --------- | ------------------------------------------------- | -------- |
| 1         | [Smallest version that runs end to end]           | [Name]   |
| 2         | [Main feature]                                    | [Name]   |
| 3         | [Second feature or polish]                        | [Name]   |
| 4         | [README, testing on a fresh clone, demo practice] | Everyone |

## Risks

| What could go wrong                     | What we will do about it                      |
| --------------------------------------- | --------------------------------------------- |
| [e.g. the website changes or blocks us] | [e.g. save sample pages locally to demo from] |
| [e.g. we run out of time]               | [e.g. we will cut feature X first]            |