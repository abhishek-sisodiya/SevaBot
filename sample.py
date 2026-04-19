from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch

model_name = "google/flan-t5-base"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

def generate_response(prompt: str) -> str:
    inputs = tokenizer(prompt, return_tensors="pt").input_ids

    outputs = model.generate(
        inputs,
        max_new_tokens=60,
        do_sample=True,
        temperature=0.7,
        top_p=0.9,
        top_k=50,
        no_repeat_ngram_size=2,  # prevent repeating ngrams
        early_stopping=True,
    )
    return tokenizer.decode(outputs[0], skip_special_tokens=True).strip()

prompt = """Instruction: You are a polite assistant that helps users book, cancel, or view seva schedules.
Respond naturally and helpfully.

Input: hi how are you
Output:"""

print("AI:", generate_response(prompt))
