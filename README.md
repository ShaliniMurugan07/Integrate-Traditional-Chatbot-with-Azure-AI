# Integrate Traditional Chatbot with Azure OpenAI Service

This project implements a **hybrid chatbot system** that combines **rule-based logic** with **Azure OpenAI capabilities**. The chatbot is designed to provide fast, deterministic responses for known queries while leveraging AI-generated responses for more complex or open-ended interactions.

This solution fulfills the *“Integrate Traditional Chatbot with AI Service”* assignment requirement using a distinct base chatbot implementation from the initial project.

---

## 🚀 Features

- **Rule-Based Response Engine**
  - Handles predefined queries instantly
  - Ensures predictable and fast responses

- **Azure OpenAI Integration**
  - Uses AI for dynamic, context-aware replies
  - Handles complex and open-ended questions

- **Additional Functionalities**
  - Real-time clock responses
  - Joke generator
  - Simulated weather responses
  - Natural language interaction

- **Robust Error Handling**
  - Graceful fallback when API requests fail
  - Prevents application crashes

---

## 🛠️ Technologies Used

- **Python 3**
- Standard Libraries:
  - `re` (pattern matching)
  - `random` (response variation)
  - `datetime` (time-based responses)
- **OpenAI Python SDK** (Azure-compatible)
- **Azure OpenAI Service** (gpt-4o-mini – Free Tier)

---

## 📥 Clone the Repository

```bash
git clone https://github.com/ShaliniMurugan07/Integrate-Traditional-Chatbot-with-Azure-AI.git
cd Integrate-Traditional-Chatbot-with-Azure-AI

---

## ⚙️ Setup Instructions (Azure Free Tier)

1. Create a free Azure account:
   [https://azure.microsoft.com/free](https://azure.microsoft.com/free)

2. Open the **Azure Portal**

3. Create an **Azure OpenAI Resource**

4. Deploy a model:

   * Model: **gpt-4o-mini**
   * Save the **deployment name**

5. Collect the following credentials:

   * Azure OpenAI Endpoint
   * API Key
   * Deployment Name

6. Open `azure_integrated_chatbot.py` and replace:

```python
AZURE_OPENAI_ENDPOINT = "your-endpoint"
AZURE_OPENAI_API_KEY = "your-api-key"
AZURE_OPENAI_DEPLOYMENT_NAME = "your-deployment-name"
```

---

## 🔐 Security Note

⚠️ **Never commit your API key to GitHub**

For production use:

* Store credentials in a `.env` file
* Use environment variables to load them securely

---

## ▶️ How to Run

1. Install dependencies:

```bash
pip install openai python-dotenv
```

2. Run the chatbot:

```bash
python azure_integrated_chatbot.py
```

---

## 🧠 How It Works

1. The chatbot first evaluates user input using **rule-based logic**
2. If a match is found → a predefined response is returned
3. If no match is found → the query is sent to **Azure OpenAI**
4. The AI generates a **contextual and intelligent response**

This hybrid approach ensures:

* **Efficiency** for common queries
* **Flexibility** for complex interactions

---

## 📌 Project Purpose

This project demonstrates:

* Integration of traditional systems with modern AI services
* Practical use of Azure OpenAI APIs
* Design of hybrid intelligent systems

---

## 📄 License

This project is for educational purposes. Modify and use as needed.

---

## 👨‍💻 Author

Developed as part of an academic assignment on chatbot and AI system integration.

```
