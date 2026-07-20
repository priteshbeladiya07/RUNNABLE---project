<div align="center">

# 🚀 RUNNABLE-project
### Learn LangChain Runnables, AI Agents & Tool Calling with Practical Examples

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)
![LangChain](https://img.shields.io/badge/LangChain-Latest-green?style=for-the-badge)
![Mistral](https://img.shields.io/badge/Mistral-AI-orange?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-red?style=for-the-badge)

A collection of **LangChain Runnable examples** demonstrating AI agents, tool calling, middleware, sequential and parallel execution, weather APIs, and news summarization using **Mistral AI**.

⭐ If you find this project useful, consider giving it a **Star**!

</div>

---

# 📌 Overview

This repository demonstrates the core concepts of **LangChain Runnables** using practical Python examples.

It includes:

- 🤖 AI Agents
- 🔗 Tool Calling
- 🌦 Weather API Integration
- 📰 News Summarization
- ⚡ RunnableSequence
- 🔀 RunnableParallel
- 🔄 RunnablePassthrough
- 🧠 Mistral AI Integration
- ✅ Human Approval Middleware

---

# ✨ Features

- AI Chat Agent
- Runnable Pipelines
- Tool Calling
- Weather Information
- News Search & Summarization
- Human Approval Middleware
- Sequential & Parallel Execution
- Beginner-Friendly Examples
- Modular Code Structure

---

# 📂 Project Structure

```text
RUNNABLE-project/
│
├── .gitignore
├── LICENSE
├── README.md
├── UI_AGENT.py
├── agent.py
├── newssummarizer.py
├── owntool.py
├── parallelrunnable.py
├── requirements.txt
├── runnablepassthrough.py
├── sequencerunnable.py
└── toolcalling.py
```

---

# 📖 File Description

## 🤖 agent.py

Main AI Agent built using LangChain and Mistral AI.

Features:

- AI Chat
- Tool Calling
- Weather Tool
- News Tool
- Middleware Support

---

## 🖥️ UI_AGENT.py

Provides a simple user interface for interacting with the AI Agent.

---

## 📰 newssummarizer.py

Searches and summarizes the latest news using the Tavily Search API.

Features:

- Latest News Search
- AI Summary
- Clean Output

---

## 🛠️ owntool.py

Shows how to build custom LangChain tools using the `@tool` decorator.

Topics Covered:

- Custom Tools
- Tool Registration
- Agent Integration

---

## ⚡ parallelrunnable.py

Example of **RunnableParallel**.

Demonstrates:

- Parallel Execution
- Multiple Outputs
- Efficient Pipelines

---

## 🔄 runnablepassthrough.py

Example of **RunnablePassthrough**.

Demonstrates:

- Passing Original Input
- Data Preservation
- Pipeline Composition

---

## ⛓️ sequencerunnable.py

Example of **RunnableSequence**.

Topics:

- Sequential Execution
- Prompt Chaining
- Multi-Step Workflows

---

## 🔧 toolcalling.py

Demonstrates LangChain Tool Calling.

Topics:

- Tool Binding
- Automatic Tool Selection
- Function Calling

---

# 🧰 Technologies Used

| Technology | Purpose |
|------------|----------|
| Python | Programming Language |
| LangChain | LLM Framework |
| Mistral AI | Large Language Model |
| Tavily API | News Search |
| OpenWeather API | Weather Data |
| Requests | HTTP Requests |
| python-dotenv | Environment Variables |

---

# 📦 Installation

Clone the repository

```bash
git clone https://github.com/priteshbeladiya07/RUNNABLE-project.git
```

Go to the project folder

```bash
cd RUNNABLE-project
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file in the project root.

```env
MISTRAL_API_KEY=your_api_key
OPENWEATHER_API_KEY=your_api_key
TAVILY_API_KEY=your_api_key
```

---

# ▶️ Run Examples

Run the AI Agent

```bash
python agent.py
```

Run the UI

```bash
python UI_AGENT.py
```

Run Tool Calling

```bash
python toolcalling.py
```

Run Runnable Sequence

```bash
python sequencerunnable.py
```

Run Runnable Parallel

```bash
python parallelrunnable.py
```

---

# 📚 Concepts Covered

- LangChain
- AI Agents
- RunnableSequence
- RunnableParallel
- RunnablePassthrough
- Tool Calling
- Middleware
- Prompt Chaining
- API Integration
- Custom Tools

---

# 🎯 Learning Outcomes

After exploring this repository, you'll understand how to:

- Build AI Agents using LangChain
- Create Custom Tools
- Integrate External APIs
- Use Middleware
- Chain Prompts
- Execute Sequential Pipelines
- Execute Parallel Pipelines
- Develop Runnable-Based Applications

---

# 🤝 Contributing

Contributions are welcome!

1. Fork this repository

2. Create a feature branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Add new feature"
```

4. Push your branch

```bash
git push origin feature-name
```

5. Open a Pull Request

---

# 📄 License

This project is licensed under the **MIT License**.

See the **LICENSE** file for details.

---

<div align="center">

## 👨‍💻 Author

### Pritesh Beladiya

**GitHub:**  
https://github.com/priteshbeladiya07

⭐ If this project helped you learn LangChain Runnables, consider giving it a **Star**!

**Happy Coding! 🚀**

</div>
