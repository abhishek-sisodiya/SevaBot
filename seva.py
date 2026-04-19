import re
from transformers import pipeline, AutoTokenizer, AutoModelForSeq2SeqLM

# Zero-shot classifier setup (uses facebook/bart-large-mnli)
intent_classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")

# GenAI setup (flan-t5-base)
model_name = "google/flan-t5-base"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

def generate_response(user_input: str, agent_reply: str) -> str:
    """
    Generate a polite, context-aware response using flan-t5.
    We feed both user input and agent’s logic reply as context.
    """
    prompt = f"""
Instruction: You are a polite assistant that helps users with seva scheduling at religious places.
You reply naturally and helpfully, based on the user input and internal scheduling result.

User Input: {user_input}

Internal Result: {agent_reply}

Your Response:
"""
    inputs = tokenizer(prompt, return_tensors="pt").input_ids
    outputs = model.generate(
        inputs,
        max_new_tokens=80,
        do_sample=True,
        temperature=0.7,
        top_p=0.9,
        top_k=50,
        no_repeat_ngram_size=2,
        early_stopping=True,
    )
    return tokenizer.decode(outputs[0], skip_special_tokens=True).strip()

class AgentController:
    def __init__(self):
        self.schedule = []

    def add_booking(self, seva_type, day_time):
        # Check for conflict (same seva + time)
        for b in self.schedule:
            if b['seva'].lower() == seva_type.lower() and b['time'].lower() == day_time.lower():
                return f"Sorry, {seva_type} is already booked for {day_time}. Please choose another time."
        self.schedule.append({"seva": seva_type, "time": day_time})
        return f"Booked {seva_type} for {day_time}."

    def cancel_booking(self, seva_type, day_time):
        before = len(self.schedule)
        self.schedule = [
            b for b in self.schedule
            if not (b['seva'].lower() == seva_type.lower() and b['time'].lower() == day_time.lower())
        ]
        if before == len(self.schedule):
            return f"No booking found for {seva_type} at {day_time}."
        else:
            return f"Canceled {seva_type} for {day_time}."

    def show_schedule(self):
        if not self.schedule:
            return "No seva bookings yet."
        lines = ["Current Seva Bookings:"]
        for idx, b in enumerate(self.schedule, 1):
            lines.append(f"{idx}. {b['seva']} at {b['time']}")
        return "\n".join(lines)

    def handle_command(self, intent, seva_type=None, day_time=None):
        if intent == "book":
            if seva_type and day_time:
                return self.add_booking(seva_type, day_time)
            else:
                return "Please specify which seva and time to book."
        elif intent == "cancel":
            if seva_type and day_time:
                return self.cancel_booking(seva_type, day_time)
            else:
                return "Please specify which seva and time to cancel."
        elif intent == "show":
            return self.show_schedule()
        else:
            return "Sorry, I didn't understand that. Please say book, cancel, or show."

# Basic entity extraction (very simple regex based, improve as needed)
def extract_entities(text):
    # Extract seva types and time phrases naively:
    seva_types = ["langar seva", "cleaning seva", "gardening seva", "prasad seva"]
    times = ["morning", "afternoon", "evening", "night", "sunday", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday"]

    # Find seva_type in text
    seva_found = None
    for seva in seva_types:
        if seva in text.lower():
            seva_found = seva
            break

    # Find day/time in text (combine day + time if possible)
    day_time_found = None
    # Look for day names + time words, like "Sunday morning"
    day_pattern = r"(sunday|monday|tuesday|wednesday|thursday|friday|saturday)"
    time_pattern = r"(morning|afternoon|evening|night)"
    day_match = re.search(day_pattern, text.lower())
    time_match = re.search(time_pattern, text.lower())

    if day_match and time_match:
        day_time_found = f"{day_match.group().capitalize()} {time_match.group()}"
    elif day_match:
        day_time_found = day_match.group().capitalize()
    elif time_match:
        day_time_found = time_match.group()

    print(seva_found, day_time_found)
    return seva_found, day_time_found

def detect_intent(text):
    candidate_labels = ["book", "cancel", "show", "other"]
    result = intent_classifier(text, candidate_labels)
    print(result)
    # Pick highest score label except 'other'
    for label, score in zip(result['labels'], result['scores']):
        if label != "other":
            return label
    return "other"

def main():
    agent = AgentController()
    print("Welcome to Seva Scheduler AI! Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        intent = detect_intent(user_input)
        seva_type, day_time = extract_entities(user_input)

        agent_reply = agent.handle_command(intent, seva_type, day_time)

        ai_response = generate_response(user_input, agent_reply)

        print(f"AI: {ai_response}\n")

if __name__ == "__main__":
    main()
