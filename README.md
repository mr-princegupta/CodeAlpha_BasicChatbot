# CodeAlpha_BasicChatbot
A simple rule-based chatbot built with Python that responds to predefined user messages using conditional statements, functions, and loops.

# 🤖 Basic Rule-Based Chatbot – Python

A simple interactive rule-based chatbot developed using Python as part of the **CodeAlpha Python Programming Internship**.

## 📌 Project Overview

The Basic Chatbot is a console-based application that interacts with users through predefined messages and responses.

It recognizes common greetings, answers simple questions, provides basic help instructions, and responds to exit commands using Python conditional statements and loops.

## ✨ Key Features

- Responds to greetings such as Hello, Hi, and Hey.
- Answers basic questions like "How are you?"
- Introduces itself when asked its name.
- Provides predefined help instructions.
- Supports Bye, Exit, and Quit commands.
- Displays fallback responses for unknown messages.
- Maintains an interactive conversation until the user exits.
- Uses a simple and beginner-friendly console interface.

## 🛠️ Technologies Used

- Python 3
- Functions
- If-Elif-Else Statements
- While Loops
- String Handling
- User Input and Output

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the Project Folder

```bash
cd CodeAlpha_BasicChatbot
```

### 3. Run the Application

```bash
python main.py
```

No additional Python packages are required.

## 💬 Example Conversation

```text
=== BASIC CHATBOT ===

You: hello
Bot: Hi! How can I help you?

You: how are you
Bot: I'm fine, thanks! How are you?

You: what is your name
Bot: I'm CodeAlpha Bot, a simple Python chatbot.

You: help
Bot: You can say hello, ask how I am, ask my name, or say bye.

You: bye
Bot: Goodbye! Have a great day!
```

## ⚙️ How It Works

1. The chatbot accepts a message from the user.
2. The input is converted to lowercase and unnecessary spaces are removed.
3. The `get_response()` function checks the message against predefined conditions.
4. A matching response is returned.
5. If no condition matches, a default response is displayed.
6. The conversation continues until the user enters an exit command.

## 📂 Project Structure

```text
CodeAlpha_BasicChatbot/
│
├── main.py
└── README.md
```

## 🎯 Learning Outcomes

Through this project, I practiced:

- Writing reusable Python functions.
- Implementing conditional logic.
- Using loops for continuous interaction.
- Handling user input and strings.
- Building a simple rule-based conversational system.

## 🎓 Internship Details

- Organization: CodeAlpha
- Internship Domain: Python Programming
- Assigned Task: Task 4 – Basic Chatbot

## 👨‍💻 Author

**Prince Gupta**

First-Year B.Tech Computer Science Engineering (AI & ML) Student

Interested in Python Programming, Artificial Intelligence, and Software Development.

---

⭐ Feel free to explore the project and its source code!
