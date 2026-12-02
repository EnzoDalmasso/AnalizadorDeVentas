import ollama

respuesta = ollama.chat(
    model="qwen2.5-coder:7b",
    messages=[{"role": "user", "content": "Respondé solo con la palabra: hola"}],
)

print(respuesta["message"]["content"])