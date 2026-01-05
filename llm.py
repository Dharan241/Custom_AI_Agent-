import subprocess
import re

def call_llm(user_input):
    text = user_input.lower()

    # 🔹 TOOL INTENT (HIGH CONFIDENCE)
    math_pattern = re.search(r"\d+\s*[\+\-\*/]\s*\d+", text)
    if math_pattern:
        return f"TOOL:calculator:{math_pattern.group()}"

    if any(word in text for word in ["time", "clock", "current time"]):
        return "TOOL:get_time:"

    # 🔹 KNOWLEDGE / EXPLANATION INTENT
    explain_words = ["what is", "explain", "define", "tell me about"]
    if any(word in text for word in explain_words):
        return run_local_llm(user_input)

    # 🔹 DEFAULT: TRY LLM, ELSE FALLBACK
    response = run_local_llm(user_input)
    if response:
        return response

    return "I’m listening. Please continue."

def run_local_llm(prompt):
    try:
        result = subprocess.run(
            ["ollama", "run", "tinyllama"],
            input=prompt,
            text=True,
            capture_output=True,
            timeout=20
        )
        output = result.stdout.strip()
        if len(output) > 20:   # avoid useless tiny replies
            return output
    except:
        pass
    return None
