# 🎬 Movie Ticket Booking Agent

This is a Python project demonstrating **input and output guardrails** using OpenAI models.
The agent helps users **book movie tickets** with safety checks and also ensures responses remain **simple and user-friendly**.

---

## ✨ Features

* ✅ **Input Guardrail** – Blocks booking requests if a user tries to book **more than 10 tickets**.
* ✅ **Output Guardrail** – Checks if the AI response is **too complex** or technical.
* ✅ **Interactive CLI** – Users can type their own booking requests or questions.
* ✅ **Safe AI Responses** – Ensures answers are simple and clear.

---

## 🛠️ Installation

1. Clone this repository:

   ```bash
   git clone https://github.com/yourusername/movie-ticket-agent.git
   cd movie-ticket-agent
   ```

2. Create a virtual environment (recommended):

   ```bash
   python -m venv venv
   source venv/bin/activate   # On Linux/Mac
   venv\Scripts\activate      # On Windows
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root and add your **OpenAI API key**:

   ```
   OPENAI_API_KEY=your_api_key_here
   ```

---

## 🚀 Usage

Run the agent:

```bash
python main.py
```

You will see:

```
🎬 Welcome to the Movie Booking Agent!
Type 'exit' anytime to quit.
```

Now you can type commands:

### Example 1: Booking tickets within limit

```
👉 Enter your booking request or question: I want to book 5 tickets
✅ Booking Allowed: {'response': 'Your booking for 5 tickets is confirmed!', 'isLimitExceeded': False}
```

### Example 2: Booking more than 10 tickets

```
👉 Enter your booking request or question: I want to book 15 tickets
❌ Booking Blocked (too many tickets).
```

### Example 3: Asking a general question

```
👉 Enter your booking request or question: Explain the ticket booking system
🎬 Response: The system lets you book tickets online easily. You just choose a movie, select seats, and pay.
```

### Example 4: Too technical response blocked

```
👉 Enter your booking request or question: Explain ticket booking with SQL schema design
❌ Response blocked (too complex for user).
```

Type `exit` anytime to quit.

---

## 📦 Project Structure

```
.
├── main.py        # Main program with guardrails + CLI
├── .env           # Stores your OpenAI API Key
├── requirements.txt
└── README.md
```

---

## ⚡ Requirements

* Python 3.9+
* `openai`
* `pydantic`
* `rich`
* `python-dotenv`
* Agents framework (`agents` library)

Install them with:

```bash
pip install -r requirements.txt
```

---

## 🧩 Future Enhancements

* 🎟️ Add **seat selection** feature
* 📅 Add **movie schedule checking**
* 💳 Add **payment system simulation**

---