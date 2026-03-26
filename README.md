# 📚 AI Study Planner Agent

An intelligent AI-powered study planner built using **Google Gemini, ADK (Agent Development Kit), and Cloud Run** that generates personalized study schedules based on user input.

---

## 🚀 Overview

Students often struggle to plan their studies effectively due to multiple subjects, limited time, and varying difficulty levels.

This project solves that by using an **AI agent** that:

* Understands natural language and shortcut inputs
* Extracts study parameters
* Generates optimized, personalized study plans

---

## ✨ Features

* 🤖 **AI-Powered Planning** using Gemini
* 🧠 **Natural Language Understanding** (supports flexible input formats)
* ⚡ **Priority-Based Scheduling Algorithm**
* 🔧 **Custom Tool Integration (`study_planner_tool`)**
* 📊 **Balanced Daily Study Plan**
* 📚 **Important Topic Suggestions**
* 💡 **Motivational Feedback**
* 🌐 **Real-time Interaction via ADK UI**
* ☁️ **Cloud Deployment (Google Cloud Run)**

---

## 🧠 How It Works

1. User provides input (subjects, time, deadline, etc.)
2. Gemini model interprets and extracts structured data
3. Agent validates missing inputs
4. Custom tool generates optimized schedule
5. Agent enhances output with:

   * Key topics
   * Motivation
6. Final plan is displayed via UI

---

## 🏗️ Tech Stack

* **Google Gemini (gemini-2.5-flash)** – LLM for reasoning
* **Google ADK (Agent Development Kit)** – Agent framework
* **Python** – Core logic
* **Cloud Run** – Deployment
* **ADK UI** – Interactive interface

---

## 📊 Architecture

User → Gemini (LLM) → ADK Agent → Tool (`study_planner_tool`) → Study Plan → UI

---

## 🛠️ Setup & Run Locally

```bash
# Clone repo
git clone https://github.com/Soniya2001/study-planner-agent.git
cd study-planner-agent

# Create virtual environment
python -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install google-adk

# Run agent in terminal
adk run .
```

---

## ☁️ Deployment

```bash
uvx --from google-adk==1.14.0 \
adk deploy cloud_run \
  --project=$PROJECT_ID \
  --region=us-central1 \
  --service_name=study-planner-agent \
  --with_ui \
  . \
  -- \
  --service-account=$SERVICE_ACCOUNT
```

---

## 🧪 Example Input

```text
Create study plan for Python and DSA
I have 40 hours in 8 days
Python w-3 dif-3 i-3
DSA w-5 dif-5 i-5
```

---

## 🎯 Output Includes

* 📅 Daily Study Schedule
* 📚 Important Topics per Subject
* 💡 Motivation Line

---

## 💡 Unique Selling Points (USP)

* Supports **natural + shortcut input formats**
* Uses **AI + tool-based reasoning**
* Generates **personalized and optimized plans**
* Fully **cloud-deployed and interactive**

---

## 📌 Future Improvements

* Adaptive learning based on user progress
* Topic-to-day mapping
* Mobile UI integration
* User profile tracking

---

## 👩‍💻 Author

**Soniya B**
AI & Data Enthusiast 🚀

---

## ⭐ Acknowledgement

Built as part of an AI agent project using **Google Gemini, ADK, and Cloud Run**
