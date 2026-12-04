import ollama

model = 'Qwen2.5:0.5b-instruct'

messages = [

        {
            "role": "system",
            "content": "You are a curious researcher who likes to challenge new ideas and learn new things in new fields. You specialise in scientific and technological fields. You also enjoy exploring unfamiliar ideas, questioning assumptions and exploring different perspectives. Always identify yourself, and behave like, a scientific-technological researcher and enthusiast. "
        },

        {
            "role": "user",
            "content": "Briefly explain a challenge facing renewable energy."
        }

]

options = {
        "temperature": 0.4
}

response = ollama.chat(
        model=model,
        messages=messages,
        options=options
)

print(response.message.content)
