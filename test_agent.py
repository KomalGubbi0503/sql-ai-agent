from agent_pipeline import run_agent

print("\nSQL AI Agent Ready. Type 'exit' to stop.\n")

while True:
    user_input = input("Enter query: ")

    if user_input.lower() == "exit":
        break

    output = run_agent(user_input)

    print("\n--- OUTPUT ---")
    print(output)
    print("\n" + "=" * 50 + "\n")