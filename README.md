# SevaBot

A conversational AI assistant for managing and scheduling volunteer service (seva) at religious places like temples, gurudwaras, and community centers. SevaBot uses natural language processing to understand user intents and provides intelligent scheduling with conflict detection.

---

## 🎯 Features

### Intelligent Intent Recognition
- **Book Seva**: Users can naturally request to book volunteer activities
- **Cancel Booking**: Remove existing bookings with natural language
- **View Schedule**: Display all current bookings and availability
- **Fallback Handling**: Gracefully handles unclear or out-of-scope requests

### Smart Scheduling
- **Conflict Detection**: Prevents double-booking of the same seva at the same time
- **Multiple Seva Types**: Supports langar seva, cleaning seva, gardening seva, prasad seva
- **Flexible Time Slots**: Morning, afternoon, evening, and night options for all days of the week
- **Day Parsing**: Understands full day names (Monday, Tuesday) and relative references (today, tomorrow)

### Natural Language Processing
- **Entity Extraction**: Automatically extracts seva types and time/day combinations from user input
- **Conversational Responses**: Uses FLAN-T5 to generate polite, context-aware replies
- **Zero-Shot Classification**: Intent detection without fine-tuning

### User-Friendly Interface
- **Interactive REPL**: Chat-like interface for seamless conversation
- **Clear Confirmations**: Provides detailed booking confirmations
- **Multi-turn Dialog**: Maintains context across multiple interactions

---

## 🏗️ Project Structure

```
seva_handler/
├── seva_handler.py          # Main production module with AgentController
├── seva.py                  # Alternative implementation (experimental)
├── sample.py                # Demo and test script
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

### Module Descriptions

| File | Purpose |
|------|---------|
| `seva_handler.py` | **Primary production code** - Contains AgentController class with full booking management, intent detection, entity extraction, and response generation |
| `seva.py` | **Alternative implementation** - Simpler zero-shot classification approach; demonstrates foundational architecture |
| `sample.py` | **Testing/demo** - Minimal example showing model loading and response generation |

---

## 🛠️ Tech Stack

### AI/ML Models
- **facebook/bart-large-mnli** - Zero-shot intent classification
- **google/flan-t5-base** - Instruction-following text generation for natural responses

### Core Libraries
```
transformers   # Hugging Face NLP library
torch          # PyTorch deep learning framework
```

**Optional Enhancements**:
- google-generativeai (for advanced NLG)
- praw (Reddit integration)
- gTTS (text-to-speech)

---

## 📋 Requirements

Python 3.8+

### Installation

```bash
pip install -r requirements.txt
```

### System Requirements
- **RAM**: Minimum 2GB+ for flan-t5-base model (CPU inference)
- **Storage**: ~1GB for downloaded models
- **GPU** (optional): Recommended for faster inference

---

## 🚀 Getting Started

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Interactive Assistant
```bash
python seva_handler.py
```

### 3. Example Interactions

```
Enter your message: Book langar seva for Sunday morning
>> Booking confirmed! You've been:
>> Booked for langar seva on Sunday morning. Looking forward to your seva!

Enter your message: Show my schedule
>> Your current bookings:
>> 1. langar seva on Sunday morning

Enter your message: Cancel langar seva on Sunday morning
>> Booking cancelled successfully. Your seva cancellation is noted.

Enter your message: Book gardening seva for Tuesday afternoon
>> Booking confirmed! You've been:
>> Booked for gardening seva on Tuesday afternoon.
```

### 4. Run Sample Demo
```bash
python sample.py
```

---

## 🔧 Architecture & How It Works

### Processing Pipeline

```
User Input (Natural Language)
        ↓
    Intent Detector
    (Zero-shot Classifier: book/cancel/show/other)
        ↓
    Entity Extractor
    (Regex-based: seva type, day/time)
        ↓
    AgentController
    (Business Logic: booking operations, conflict check)
        ↓
    Response Generator
    (FLAN-T5: Natural language response generation)
        ↓
    Conversational Output to User
```

### Key Components

#### **AgentController** (seva_handler.py)
The core business logic class:

```python
controller = AgentController()

# Add a booking
controller.add_booking("langar seva", "Sunday morning")

# Cancel a booking  
controller.cancel_booking("tuesday afternoon")

# View schedule
controller.show_schedule()

# Handle a natural language command
response = controller.handle_command("Book cleaning seva for Monday evening")
```

#### **Intent Detection**
Classifies user input into 4 categories:
- `book` - Request to schedule seva
- `cancel` - Request to remove booking
- `show` - Request to view schedule
- `other` - Out of scope or unclear

#### **Entity Extraction**
Uses regex patterns to extract:
- **Seva Types**: langar, cleaning, gardening, prasad
- **Day/Time**: Day names (Monday-Sunday) + time slots (morning/afternoon/evening/night)

#### **Conflict Detection**
Prevents duplicate bookings:
```python
# This will fail if user already booked the same seva at the same time
add_booking("langar seva", "Sunday morning")
add_booking("langar seva", "Sunday morning")  # ❌ Conflict!
```

#### **Response Generation**
FLAN-T5 generates contextual responses:
```python
Input: "I want to do gardening on Tuesday afternoon"
Agent Processing: langar seva detected, Tuesday afternoon scheduled
Generated Response: "Thank you for your interest! You're now booked 
for gardening seva on Tuesday afternoon. We appreciate your service!"
```

---

## 📊 Supported Seva Types

- **langar seva** - Community meal preparation and serving
- **cleaning seva** - Temple/premise cleaning
- **gardening seva** - Maintenance of gardens and outdoor areas
- **prasad seva** - Distribution of blessed food

## 📅 Supported Time Slots

- **Days**: Monday through Sunday
- **Times**: Morning, Afternoon, Evening, Night

---

## 🔌 Model Configuration

Default settings in `seva_handler.py`:

```python
model_name = "google/flan-t5-base"
max_new_tokens = 80          # Limit response length
temperature = 0.7            # Creativity level
top_p = 0.9                  # Nucleus sampling
top_k = 50                   # Top-k sampling
no_repeat_ngram_size = 2     # Prevent repetition
```

### Model Size Options

| Model | Size | Speed | Quality |
|-------|------|-------|---------|
| flan-t5-small | ~60MB | ⚡⚡⚡ Fast | Good |
| flan-t5-base | ~990MB | ⚡⚡ Medium | **Best** |
| flan-t5-large | ~3.2GB | ⚡ Slow | Excellent |

---

## 💾 Data Persistence

**Current Implementation**: In-memory storage (bookings lost when program exits)

**Future Enhancement**: 
- SQLite database integration
- Multi-user support with authentication
- Persistent booking history

---

## 🐛 Known Limitations

- ⚠️ **No Database**: Bookings are lost when the program stops
- ⚠️ **Regex-Based Extraction**: Entity extraction may fail with unusual phrasing
- ⚠️ **No Authentication**: No multi-user isolation or user management
- ⚠️ **Resource-Heavy**: Requires significant VRAM for model inference
- ⚠️ **Limited Seva Types**: Only 4 predefined seva types (can be extended)

---

## 🚀 Future Enhancements

- [ ] **Database Integration**: Persistent storage with SQLite/PostgreSQL
- [ ] **Multi-User Support**: User authentication and personal schedules
- [ ] **Advanced NLU**: Fine-tuned models for domain-specific language
- [ ] **Voice Interface**: Speech-to-text and text-to-speech capability
- [ ] **Calendar Integration**: Sync with Google Calendar, Outlook
- [ ] **Notification System**: Email/SMS reminders for upcoming seva
- [ ] **Admin Dashboard**: Manage seva offerings and view statistics
- [ ] **Mobile App**: Companion mobile application
- [ ] **Multi-Language**: Support for Hindi, Gujarati, etc.
- [ ] **Recurring Bookings**: Schedule recurring seva sessions

---

## 📚 Usage Examples

### Example 1: Basic Booking
```python
from seva_handler import AgentController

controller = AgentController()
response = controller.handle_command("Book langar seva for Monday morning")
print(response)
```

### Example 2: Complete Workflow
```python
from seva_handler import AgentController

controller = AgentController()

# Book a seva
print(controller.handle_command("I want to help with cleaning on Friday evening"))

# View all bookings
print(controller.show_schedule())

# Cancel a booking
print(controller.handle_command("Cancel my Friday cleaning seva"))

# Verify cancellation
print(controller.show_schedule())
```

### Example 3: Intent Handling
```python
# The system handles various phrasings
queries = [
    "Book prasad seva for Wednesday afternoon",
    "Schedule gardening seva Tuesday morning",
    "I'd like to book langar seva for Sunday",
    "Remove my Monday afternoon booking",
    "What are my current bookings?",
    "Tell me a joke"  # This will be handled as 'other'
]

for query in queries:
    response = controller.handle_command(query)
    print(f"User: {query}")
    print(f"Bot: {response}\n")
```

---

## 🔍 Troubleshooting

### Issue: Model Takes Too Long to Load
**Solution**: Use a smaller model for faster startup
```python
model_name = "google/flan-t5-small"  # Instead of flan-t5-base
```

### Issue: Out of Memory Error
**Solution**: Reduce batch size or use CPU-only inference
```bash
export CUDA_VISIBLE_DEVICES=""  # Force CPU-only
```

### Issue: Regex Fails to Extract Entities
**Workaround**: Use standardized phrases or extend regex patterns in `seva_handler.py`

### Issue: Intent Detection Not Accurate
**Solution**: Provide more explicit keywords (e.g., "Book" instead of "Schedule")

---

## 📝 Code Examples

### Adding Custom Seva Types

Edit the entity extraction section in `seva_handler.py`:

```python
# Add to the regex pattern:
seva_pattern = r'(langar|cleaning|gardening|prasad|cooking)'  # Add 'cooking'
```

### Modifying Response Generation

```python
# In seva_handler.py, adjust the prompt:
prompt = f"User is requesting to {intent} seva. Respond warmly and confirm the booking."
```

---

## 🤝 Contributing

To extend SevaBot:

1. **Add New Seva Types**: Extend regex patterns and seva list
2. **Improve Entity Extraction**: Replace regex with NER (Named Entity Recognition)
3. **Fine-tune Models**: Train on domain-specific data for better accuracy
4. **Add Persistence**: Integrate SQLite or PostgreSQL
5. **Enhance NLG**: Use more powerful models (GPT, Gemini)

---

## 📄 License

[Add your license here]

---

## 📞 Support

For issues or questions:
1. Check the [Troubleshooting](#troubleshooting) section
2. Review example interactions in [Getting Started](#-getting-started)
3. Consult the code comments in `seva_handler.py`

---

## 📊 Performance Metrics

**Typical Performance** (on standard CPU):
- **Model Load Time**: 30-60 seconds
- **Intent Detection**: ~100ms per input
- **Entity Extraction**: ~10ms per input
- **Response Generation**: 500ms-2s per input
- **Total Latency**: ~1-3 seconds per user query

---

**Version**: 1.0.0  
**Last Updated**: April 2026  
**Status**: ✅ Production-Ready Prototype
