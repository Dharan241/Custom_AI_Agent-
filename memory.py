import json

MEMORY_FILE = "memory.json"

def load_memory():
    try:
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save_memory(memory):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=2)

# 🔹 NEW: Save a fact
def save_fact(key, value):
    memory = load_memory()
    memory.append({
        "type": "fact",
        "key": key,
        "value": value
    })
    save_memory(memory)

# 🔹 NEW: Get a fact
def get_fact(key):
    memory = load_memory()
    for item in memory:
        if item.get("type") == "fact" and item.get("key") == key:
            return item.get("value")
    return None
