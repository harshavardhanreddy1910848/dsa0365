from transformers import pipeline

translator = pipeline(
    task="text2text-generation",
    model="Helsinki-NLP/opus-mt-en-fr"
)

result = translator("How are you?")

print(result[0]["generated_text"])