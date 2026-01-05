from agent import agent

print("🤖 AI Agent Started (type 'exit' to quit)")

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break

    reply = agent(user_input)
    print("Agent:", reply)
