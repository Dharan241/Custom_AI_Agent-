# 🤖 Hybrid AI Agent (Context-Aware)

## 📌 Project Overview
This project is a **Hybrid AI Agent** developed using Python that can interact with users through a command-line interface.  
The agent is designed to understand user input, maintain conversational context, and generate intelligent responses using decision logic and LLM integration.

The project demonstrates how real-world AI assistants work by combining:
- Context handling
- Decision-making logic
- Local LLM fallback support
- Modular architecture

---

## 🎯 Objectives
- To design and implement a simple AI agent from scratch
- To understand how conversational agents process user input
- To apply context-aware response generation
- To support local LLM usage for offline execution
- To build a scalable and maintainable AI system

---

## 🛠️ Technologies Used
- **Python**
- **Local LLM (Ollama / LLaMA-based models)**
- **OpenAI-compatible API structure**
- **Command Line Interface (CLI)**
- **Modular Programming Approach**

---

## 🧩 Project Structure
ai_agent/
│
├── main.py # Application entry point
├── agent.py # Core decision-making logic
├── llm.py # LLM interaction (local/cloud)
├── memory.py # Context and conversation memory
├── utils.py # Helper and utility functions
└── README.md # Project documentation


---

## ⚙️ How the AI Agent Works
1. The user enters a query through the terminal
2. The input is passed to the agent module
3. The agent checks previous conversation context
4. Based on logic:
   - Responds directly, or
   - Calls the LLM for response generation
5. The response is displayed to the user

---

## 🧠 Key Features
- Context-aware responses
- Modular and scalable design
- Local LLM fallback support
- Clean separation of logic
- Beginner-friendly implementation

---

## ▶️ How to Run the Project

### Step 1: Clone the Repository
```bash
git clone https://github.com/your-username/ai-agent.git
cd ai-agent

Step 2: Create Virtual Environment (Optional)
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

Step 3: Install Dependencies
pip install -r requirements.txt

Step 4: Run the AI Agent
python main.py
