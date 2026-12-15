import json
import os
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

import requests
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR.parent / ".env")
load_dotenv(BASE_DIR / ".env")


def prompt_int(label: str, min_val: int, max_val: int, default: int | None = None) -> int:
    while True:
        suffix = f" [{default}]" if default is not None else ""
        raw = input(f"{label}{suffix}: ").strip()
        if not raw and default is not None:
            return default
        try:
            val = int(raw)
            if min_val <= val <= max_val:
                return val
        except ValueError:
            pass
        print(f"  Please enter a whole number between {min_val} and {max_val}.")


def prompt_float(label: str, min_val: float, max_val: float, default: float | None = None) -> float:
    while True:
        suffix = f" [{default}]" if default is not None else ""
        raw = input(f"{label}{suffix}: ").strip()
        if not raw and default is not None:
            return default
        try:
            val = float(raw)
            if min_val <= val <= max_val:
                return val
        except ValueError:
            pass
        print(f"  Please enter a number between {min_val} and {max_val}.")


def prompt_choice(label: str, options: List[str], default: str) -> str:
    opt_str = "/".join(options)
    while True:
        raw = input(f"{label} ({opt_str}) [{default}]: ").strip().lower()
        if not raw:
            return default
        if raw in options:
            return raw
        print(f"  Choose one of: {opt_str}")


# ---------------------------------------------------------
# 1. PERCEIVE: Gather user inputs and load environment state
# ---------------------------------------------------------
def perceive() -> Dict[str, Any]:
    print("\n=== GYM WORKOUT SPLIT AGENT — PERCEIVE ===")
    name = input("Your name [Athlete]: ").strip() or "Athlete"
    age = prompt_int("Age (years)", 13, 90, default=20)
    height_cm = prompt_float("Height (cm)", 120.0, 230.0, default=175.0)
    weight_kg = prompt_float("Weight (kg)", 35.0, 250.0, default=72.0)
    sex = prompt_choice("Sex for metabolic baseline", ["male", "female"], default="male")
    experience = prompt_choice(
        "Training experience", ["beginner", "intermediate", "advanced"], default="beginner"
    )
    days_per_week = prompt_int("Workout days per week", 2, 6, default=4)
    equipment = prompt_choice(
        "Available equipment", ["full_gym", "dumbbells", "bodyweight"], default="full_gym"
    )
    goal = prompt_choice(
        "Primary goal", ["hypertrophy", "strength", "fat_loss"], default="hypertrophy"
    )
    notes = input("Any injuries, weak points, or focus areas? [none]: ").strip() or "none"

    catalog_path = BASE_DIR / "exercises.json"
    with open(catalog_path, "r", encoding="utf-8") as f:
        exercises = json.load(f).get("exercises", [])

    history_path = BASE_DIR / "history.json"
    history: List[Dict[str, Any]] = []
    if history_path.exists():
        try:
            with open(history_path, "r", encoding="utf-8") as f:
                history = json.load(f)
        except json.JSONDecodeError:
            history = []

    return {
        "name": name,
        "age": age,
        "height_cm": height_cm,
        "weight_kg": weight_kg,
        "sex": sex,
        "experience": experience,
        "days_per_week": days_per_week,
        "equipment": equipment,
        "goal": goal,
        "notes": notes,
        "exercises": exercises,
        "previous_sessions": len(history),
    }


# ---------------------------------------------------------
# 2. DECIDE: Compute metrics, choose split & build program
# ---------------------------------------------------------
def compute_metrics(state: Dict[str, Any]) -> Dict[str, Any]:
    height_m = state["height_cm"] / 100.0
    bmi = round(state["weight_kg"] / (height_m ** 2), 1)

    base_bmr = 10 * state["weight_kg"] + 6.25 * state["height_cm"] - 5 * state["age"]
    bmr = base_bmr + (5 if state["sex"] == "male" else -161)
    tdee = round(bmr * 1.375)

    if state["goal"] == "fat_loss":
        target_calories = tdee - 400
        protein_g = round(state["weight_kg"] * 2.0)
    elif state["goal"] == "strength":
        target_calories = tdee + 200
        protein_g = round(state["weight_kg"] * 1.8)
    else:
        target_calories = tdee + 250
        protein_g = round(state["weight_kg"] * 1.9)

    return {
        "bmi": bmi,
        "estimated_tdee": tdee,
        "target_calories": target_calories,
        "daily_protein_g": protein_g,
    }


def select_split_blueprint(days: int, goal: str, experience: str) -> Dict[str, Any]:
    if goal == "strength":
        rep_range, rest_sec, base_sets = "3-6 reps", "120-180s", 4
    elif goal == "fat_loss":
        rep_range, rest_sec, base_sets = "12-15 reps", "45-60s", 3
    else:
        rep_range, rest_sec, base_sets = "8-12 reps", "60-90s", 3

    if experience == "advanced":
        base_sets += 1

    if days <= 3:
        split_name = "Full Body Split"
        day_themes = [
            ["chest", "back", "legs", "shoulders"],
            ["legs", "chest", "back", "core"],
            ["back", "shoulders", "legs", "biceps", "triceps"],
        ][:days]
    elif days == 4:
        split_name = "Upper / Lower Split"
        day_themes = [
            ["chest", "back", "shoulders", "biceps", "triceps"],
            ["legs", "core"],
            ["chest", "back", "shoulders", "triceps", "biceps"],
            ["legs", "core"],
        ]
    else:
        split_name = "Push / Pull / Legs Split"
        ppl_cycle = [
            ["chest", "shoulders", "triceps"],
            ["back", "biceps", "core"],
            ["legs", "core"],
        ]
        day_themes = [ppl_cycle[i % 3] for i in range(days)]

    return {
        "split_name": split_name,
        "sets": base_sets,
        "rep_range": rep_range,
        "rest": rest_sec,
        "day_themes": day_themes,
    }


def generate_fallback_markdown(
    state: Dict[str, Any], metrics: Dict[str, Any], blueprint: Dict[str, Any]
) -> str:
    available = [
        ex for ex in state["exercises"] if state["equipment"] in ex.get("equipment", [])
    ]
    by_muscle: Dict[str, List[str]] = {}
    for ex in available:
        by_muscle.setdefault(ex["muscle"], []).append(ex["name"])

    lines = [
        f"# Personalized Workout Split for {state['name']}",
        "",
        "## Athlete Profile & Targets",
        f"- **Age / Sex:** {state['age']} yrs / {state['sex'].title()}",
        f"- **Height / Weight / BMI:** {state['height_cm']} cm / {state['weight_kg']} kg / **BMI {metrics['bmi']}**",
        f"- **Experience & Goal:** {state['experience'].title()} | **{state['goal'].replace('_', ' ').title()}**",
        f"- **Daily Targets:** ~**{metrics['target_calories']} kcal** (TDEE ~{metrics['estimated_tdee']} kcal) | **~{metrics['daily_protein_g']}g protein**",
        f"- **Notes:** {state['notes']}",
        "",
        "## Training Parameters",
        f"- **Split:** {blueprint['split_name']} ({state['days_per_week']} days/week, equipment: `{state['equipment']}`)",
        f"- **Prescription:** {blueprint['sets']} sets x {blueprint['rep_range']} | Rest: {blueprint['rest']}",
        "- **Progression Rule:** Add +2.5 kg (or +1-2 reps) once you hit the top of the target rep range with clean form.",
        "",
        "## Weekly Schedule",
    ]

    used_index: Dict[str, int] = {}
    for day_num, muscles in enumerate(blueprint["day_themes"], start=1):
        lines.append(f"### Day {day_num} ({', '.join(m.title() for m in muscles)})")
        for m in muscles:
            pool = by_muscle.get(m) or by_muscle.get("chest") or ["Push-Ups"]
            idx = used_index.get(m, 0) % len(pool)
            used_index[m] = idx + 1
            exercise_name = pool[idx]
            lines.append(
                f"- **{exercise_name}** ({m.replace('_', ' ').title()}): "
                f"{blueprint['sets']} sets x {blueprint['rep_range']} (Rest {blueprint['rest']})"
            )
        lines.append("")

    return "\n".join(lines).strip() + "\n"


def call_openrouter_if_configured(
    state: Dict[str, Any], metrics: Dict[str, Any], blueprint: Dict[str, Any], fallback_md: str
) -> str:
    api_key = os.getenv("OPENROUTER_API_KEY", "").strip()
    if not api_key:
        return fallback_md

    model = os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini").strip()
    filtered_exercises = [
        ex["name"] + f" ({ex['muscle']}, {ex['type']})"
        for ex in state["exercises"]
        if state["equipment"] in ex.get("equipment", [])
    ]

    prompt = (
        "Create a clear, practical Markdown workout split for this user.\n"
        f"Profile: {json.dumps({k: v for k, v in state.items() if k != 'exercises'})}\n"
        f"Metrics: {json.dumps(metrics)}\n"
        f"Split Blueprint: {json.dumps(blueprint)}\n"
        f"Allowed Exercises: {', '.join(filtered_exercises)}\n"
        "Include athlete metrics, day-by-day exercises with sets/reps/rest, and a brief progressive overload rule."
    )

    try:
        resp = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": model,
                "messages": [
                    {"role": "system", "content": "You are an evidence-based strength and conditioning coach."},
                    {"role": "user", "content": prompt},
                ],
                "temperature": 0.4,
            },
            timeout=20,
        )
        resp.raise_for_status()
        data = resp.json()
        content = data["choices"][0]["message"]["content"].strip()
        return content + "\n" if content else fallback_md
    except Exception as exc:
        print(f"  [Note: OpenRouter call skipped ({exc}); using deterministic split engine.]")
        return fallback_md


def decide(state: Dict[str, Any]) -> str:
    print("\n=== GYM WORKOUT SPLIT AGENT — DECIDE ===")
    metrics = compute_metrics(state)
    blueprint = select_split_blueprint(state["days_per_week"], state["goal"], state["experience"])
    print(
        f"Computed BMI: {metrics['bmi']} | Protein target: {metrics['daily_protein_g']}g/day | "
        f"Selected split: {blueprint['split_name']}"
    )
    fallback_md = generate_fallback_markdown(state, metrics, blueprint)
    return call_openrouter_if_configured(state, metrics, blueprint, fallback_md)


# ---------------------------------------------------------
# 3. ACT: Display plan, export Markdown & record history
# ---------------------------------------------------------
def act(state: Dict[str, Any], plan_markdown: str) -> None:
    print("\n=== GYM WORKOUT SPLIT AGENT — ACT ===")
    print(plan_markdown)

    output_file = BASE_DIR / "workout_plan.md"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(plan_markdown)

    history_file = BASE_DIR / "history.json"
    history: List[Dict[str, Any]] = []
    if history_file.exists():
        try:
            with open(history_file, "r", encoding="utf-8") as f:
                history = json.load(f)
        except json.JSONDecodeError:
            history = []

    history.append(
        {
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "name": state["name"],
            "goal": state["goal"],
            "days_per_week": state["days_per_week"],
            "equipment": state["equipment"],
        }
    )
    with open(history_file, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2)

    print(f"Saved workout plan to: {output_file}")
    print(f"Logged session to: {history_file}")


def main() -> None:
    state = perceive()
    plan_markdown = decide(state)
    act(state, plan_markdown)


if __name__ == "__main__":
    main()
