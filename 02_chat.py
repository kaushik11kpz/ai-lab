from client import client, MODEL

history = [{"role": "system", "content": "You are a helpful senior engineer. Be concise."}]

while True:
    user_input = input("You: ")
    if user_input.strip().lower() == "quit":
        break

    history.append({"role": "user", "content": user_input})
    chat = client.chat.completions.create(
        model=MODEL,
        messages=history,
        max_tokens=4000,
    )   
    print(chat.choices[0].message.content)
    history.append({"role": "assistant", "content": chat.choices[0].message.content})
    print(f"Prompt tokens: {chat.usage.prompt_tokens}")
