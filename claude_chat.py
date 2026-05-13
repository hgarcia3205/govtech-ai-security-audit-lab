from anthropic import Anthropic

client = Anthropic()

MODEL = "claude-sonnet-4-6"

messages = []

print("Claude CLI Chat")
print("Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye.")
        break

    messages.append({"role": "user", "content": user_input})

    try:
        response = client.messages.create(
            model=MODEL,
            max_tokens=800,
            messages=messages,
        )

        assistant_reply = response.content[0].text
        print("\nClaude:", assistant_reply, "\n")

        messages.append({"role": "assistant", "content": assistant_reply})

    except Exception as e:
        print("\nError:", e, "\n")
