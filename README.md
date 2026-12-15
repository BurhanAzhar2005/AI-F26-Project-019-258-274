# Gym Workout Split Agent (`AI-F26-Project-019-258-274`)

A local Python AI agent that follows a **Perceive -> Decide -> Act** loop to generate personalized gym workout splits based on user metrics, available equipment, and training goals.

## Project Structure
- `PROPOSAL.md` - Team project proposal and Mermaid architecture diagram
- `members/` - Group member profile files
- `gym_agent/agent.py` - Main agent implementing Perceive, Decide, and Act stages
- `gym_agent/exercises.json` - Local exercise catalog with muscle group, type, and equipment tags
- `requirements.txt` - Python package dependencies
- `.env.example` - Template for optional OpenRouter API configuration

## Setup & Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. *(Optional)* Copy `.env.example` to `.env` if you want to enable OpenRouter LLM responses (runs offline with a rule-based fallback if omitted):
   ```bash
   cp .env.example .env
   ```
3. Run the agent:
   ```bash
   python gym_agent/agent.py
   ```
