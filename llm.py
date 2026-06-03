import ollama


MODEL_NAME = "qwen3-coder:480b-cloud"


def generate_response(prompt):

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]