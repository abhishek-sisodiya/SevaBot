# real_time_seva_ai.py

from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline


# Load zero-shot classifier for intent + seva detection
classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")

model_name = "google/flan-t5-base"  # You can use "flan-t5-small" if needed
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

generator = pipeline("text2text-generation", model=model, tokenizer=tokenizer)

# Possible intents and seva types
intents = ["book_seva", "cancel_seva", "show_schedule", "none"]
seva_types = ["langar", "cleaning", "seva"]

# In-memory schedule (demo only)
schedule = []

def extract_intent_seva(text):
    intent_result = classifier(text, intents)
    intent = intent_result['labels'][0] if intent_result['scores'][0] > 0.5 else "none"
    
    seva_result = classifier(text, seva_types)
    seva = seva_result['labels'][0] if seva_result['scores'][0] > 0.5 else None
    
    return intent, seva

def generate_response(intent, seva, text):
    if intent == "book_seva" and seva:
        schedule.append({"seva": seva, "user": "You"})

        # Simpler and more direct prompt for FLAN
        
        prompt = f"""
Instruction: You are a polite assistant that helps users book, cancel, or view seva (volunteer service) schedules at religious places.
Respond in a natural and helpful way.

Input: Book langar seva for Sunday morning
Output: Sure! I’ve booked langar seva for you on Sunday morning. Let me know if you need any changes.

Input: {text}
Output:
""".strip()

        result = generator(prompt, max_new_tokens=100, temperature=0.7, do_sample=True)[0]['generated_text']
        print(schedule)
        return result

    elif intent == "cancel_seva":
        if schedule:
            cancelled = schedule.pop()
            print(schedule)
            return f"Cancelled your seva booking for {cancelled['seva']}."
        else:
            return "You have no seva bookings to cancel."

    elif intent == "show_schedule":
        if not schedule:
            return "You have no seva bookings."
        else:
            return "Your bookings:\n" + "\n".join([f"- {item['seva']}" for item in schedule])

    else:
       
        prompt = f"""
        Instruction: Instruction: You are a polite assistant that helps users

        Input: {text}
        Output:
        """.strip()

        response = generator(prompt, max_new_tokens=60)[0]['generated_text']
        return response

def main():
    print("Welcome to Seva Scheduler AI. Type 'exit' to quit.")
    while True:
        user_input = input("\nYou: ")
        if user_input.lower() == "exit":
            print("Goodbye!")
            break
        
        intent, seva = extract_intent_seva(user_input)
        reply = generate_response(intent, seva, user_input)
        print(f"AI: {reply}")

if __name__ == "__main__":
    main()
