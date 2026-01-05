from llm import call_llm
from tools import calculator, get_time
from memory import load_memory, save_memory, save_fact, get_fact

def agent(user_input):
    text = user_input.lower()

    # 🧠 MEMORY RULES
    if text.startswith("remember"):
        fact = user_input.replace("remember", "").strip()
        save_fact("about_user", fact)
        return "Got it! I’ll remember that."

    if "who am i" in text:
        fact = get_fact("about_user")
        if fact:
            return f"You told me: {fact}"
        return "I don’t know yet. You can tell me by saying 'remember ...'"

    # 🤖 DECISION
    decision = call_llm(user_input)

    if decision.startswith("TOOL:"):
        parts = decision.split(":", 2)
        tool = parts[1]
        arg = parts[2] if len(parts) > 2 else ""

        if tool == "calculator":
            result = calculator(arg)
        elif tool == "get_time":
            result = get_time()
        else:
            result = "Unknown tool"

        save_memory(load_memory() + [{"user": user_input, "agent": result}])
        return result

    save_memory(load_memory() + [{"user": user_input, "agent": decision}])
    return decision
