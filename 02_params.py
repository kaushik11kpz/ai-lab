from client import client, MODEL

def ask(prompt, system=None, temperature=0.7, max_tokens=3000):
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    r = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
    )
    print(f"[finish_reason={r.choices[0].finish_reason}]")
    return r.choices[0].message.content

prompt = "Give me a one-line tagline for a payments startup."

print("--- temperature 0, five runs ---")
for _ in range(5):
    print(ask(prompt, temperature=0))

print("--- temperature 1.0, five runs ---")
for _ in range(5):
    print(ask(prompt, temperature=1.0))

print("--- with a system prompt ---")
print(ask("Tell me about Accenture", system="You are a blunt analyst. Answer in exactly 2 lines."))

print("--- max_tokens=20 ---")
print(ask("Tell me about Accenture", max_tokens=20))

#message = [{"role": "user", "content": "Give me a one-line tagline for a payments startup."},
#           {"role": "assistant", "content": "PayFast: Revolutionizing Payments, One Transaction at a Time."},]

