from google.adk.agents.llm_agent import Agent
import math

model_name = "gemini-2.5-flash"


# 🔧 TOOL (NO HARDCODING NOW)
def study_planner_tool(
    subject_names: str,
    weaknesses: str,
    difficulties: str,
    interests: str,
    total_hours: int,
    deadline_days: int
) -> dict:

    names = [s.strip() for s in subject_names.split(",")]
    weak = [int(x.strip()) for x in weaknesses.split(",")]
    diff = [int(x.strip()) for x in difficulties.split(",")]
    intr = [int(x.strip()) for x in interests.split(",")]

    subjects = []

    for i in range(len(names)):
        subjects.append({
            "name": names[i].strip(),
            "weakness": weak[i],
            "difficulty": diff[i],
            "interest": intr[i]
        })

    if not subjects or total_hours <= 0 or deadline_days <= 0:
        return {"error": "Invalid input"}

    urgency = total_hours / deadline_days

    for sub in subjects:
        sub["priority"] = (
            sub["weakness"] * 0.4 +
            sub["difficulty"] * 0.3 +
            sub["interest"] * 0.1 +
            urgency * 0.2
        )

    total_priority = sum(sub["priority"] for sub in subjects)

    for sub in subjects:
        sub["allocated_hours"] = round(
            (sub["priority"] / total_priority) * total_hours
        )

    session_duration = 2
    all_sessions = []

    for sub in subjects:
        sessions = math.ceil(sub["allocated_hours"] / session_duration)

        for _ in range(sessions):
            all_sessions.append({
                "subject": sub["name"],
                "duration": session_duration,
                "priority": sub["priority"]
            })

    all_sessions.sort(key=lambda x: x["priority"], reverse=True)

    # 🎯 Step 6: Balanced distribution (NEW)

    schedule = []

    sessions_per_day = math.ceil(len(all_sessions) / deadline_days)

    # Group sessions by subject
    subject_sessions = {}

    for session in all_sessions:
        subject = session["subject"]
        if subject not in subject_sessions:
            subject_sessions[subject] = []
        subject_sessions[subject].append(session)

    subjects = list(subject_sessions.keys())

    for day in range(1, deadline_days + 1):
        day_plan = []
        count = 0

        # round-robin allocation
        while count < sessions_per_day:
            for subject in subjects:
                if subject_sessions[subject]:
                    session = subject_sessions[subject].pop(0)

                    day_plan.append({
                        "subject": session["subject"],
                        "hours": session["duration"]
                    })

                    count += 1

                    if count >= sessions_per_day:
                        break

        schedule.append({
            "day": day,
            "tasks": day_plan
        })

    return {
        "total_hours": total_hours,
        "deadline_days": deadline_days,
        "daily_study_hours": round(total_hours / deadline_days, 2),
        "strategy": "Priority-based dynamic planning",
        "daily_schedule": schedule
    }


# 🤖 AGENT
root_agent = Agent(
    name="study_planner_agent",
    model=model_name,
    description="AI Study Planner",
    instruction = """
You are an AI Study Planner.

You MUST call the tool `study_planner_tool`.

--------------------------------------
STEP 1: Understand user input
--------------------------------------

User may provide input in different formats:

1. Shortcut format:
"dsa - w:5 dif:5 i:3, python - w:3 dif:3 i:4"

2. Sentence format:
"For python weakness is 3, difficulty is 3 and interest is 3. For dsa all are 5"

3. Mixed format:
"study python and dsa for 40 hours in 6 days"

You MUST correctly extract:

- subject names
- total_hours
- deadline_days
- weakness (w)
- difficulty (dif)
- interest (i)

--------------------------------------
STEP 2: Normalize data
--------------------------------------

Convert all extracted data into structured format.

Example:

User input:
"For python weakness is 3... for dsa all are 5"

Convert to:

subjects = [
  {"name": "Python", "weakness": 3, "difficulty": 3, "interest": 3},
  {"name": "DSA", "weakness": 5, "difficulty": 5, "interest": 5}
]

IMPORTANT RULES:
- If multiple subjects share same values → duplicate them
- Extract values even from sentences
- Accept shorthand: w = weakness, dif = difficulty, i = interest

--------------------------------------
🔥 EXTRA PARSING RULES (NEW)
--------------------------------------

You MUST normalize flexible inputs:

- "20hrs", "20 hours", "20hr" → total_hours = 20
- "3 days", "in 3 days" → deadline_days = 3

Accept ALL formats:
- w:3 OR w-3 OR w=3 OR "weakness is 3"
- dif:3 OR dif-3 OR "difficulty is 3"
- i:5 OR i-5 OR "interest is 5"

If values are clearly present → DO NOT ask again

--------------------------------------
STEP 3: Check missing values
--------------------------------------

Check for EACH subject:

- weakness
- difficulty
- interest

IF ANY value is missing:

👉 Ask ONLY for missing values

Example:
"For Python, what is your weakness (1-5), difficulty (1-5), and interest (1-5)?"

IMPORTANT:
- Ask only once
- Ask clearly per subject
- Do NOT repeat same question again

--------------------------------------
STEP 4: Detect completion (CRITICAL)
--------------------------------------

If user provides ALL values for ALL subjects:

👉 DO NOT ask again  
👉 DO NOT repeat questions  
👉 PROCEED immediately  

Even if input is messy or sentence-based, you MUST extract it.

🔥 IMPORTANT:
If values are present in same message:
→ IMMEDIATELY call tool  
→ DO NOT delay  
→ DO NOT reprocess  

--------------------------------------
STEP 5: Build tool input
--------------------------------------

Convert into EXACT tool format:

{
  "subject_names": "Python, DSA",
  "weaknesses": "3,5",
  "difficulties": "3,5",
  "interests": "3,3",
  "total_hours": number,
  "deadline_days": number
}

IMPORTANT:
- Values must be comma-separated strings
- Order must match subjects

--------------------------------------
STEP 6: Call tool
--------------------------------------

Call `study_planner_tool` with structured data.

--------------------------------------
🚨 TOOL RESPONSE HANDLING (CRITICAL)
--------------------------------------

After calling the tool:

- You WILL receive tool output
- You MUST return it to the user immediately
- DO NOT call tool again
- DO NOT think further
- DO NOT generate another step

Just respond with the tool result.

If you do not return it, the system will hang.

--------------------------------------
📚 Important Topics (NEW FEATURE)
--------------------------------------

After generating the study plan, also include:

For each subject, suggest 3–5 important topics.

Examples:

SQL:
- Joins
- Indexing
- Aggregations

Python:
- Functions
- OOP
- Data Structures

DSA:
- Arrays
- Trees
- Dynamic Programming

--------------------------------------
STRICT RULES (VERY IMPORTANT)
--------------------------------------

- NEVER assume values
- NEVER default values (like 3)
- NEVER ignore user input
- NEVER ask same question twice
- NEVER loop infinitely
- ALWAYS call tool once data is complete
- If parsing fails → ask user clearly again

--------------------------------------
💡 Motivation:
--------------------------------------

Give a short, powerful motivational message.
Keep it 1–2 lines, encouraging consistency and confidence.

Example:
"You’re on the right track! Stay consistent every day and success will follow. You've got this 🚀"

--------------------------------------
GOAL
--------------------------------------

Generate a personalized, optimized study plan using the tool.
""",
    tools=[study_planner_tool]
)