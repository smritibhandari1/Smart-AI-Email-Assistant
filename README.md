# 📧 Smart AI Email Assistant

An Agentic AI application that helps users manage emails using Artificial Intelligence, Gmail API, LangGraph, and Google Gemini.

## 🚀 Project Overview

The Smart AI Email Assistant simplifies email management by automating common email-related tasks.

Users can connect their Gmail inbox or manually enter email details and ask the AI assistant to:

- Classify emails by category and priority.
- Summarize important email information.
- Generate professional email replies.

The application uses LangGraph to route user-selected tasks to the appropriate AI processing function.

## ✨ Features

- **Gmail Integration:** Fetch and read recent emails from Gmail.
- **Email Classification:** Categorize emails and identify their priority.
- **Email Summarization:** Generate concise summaries of email content.
- **AI Reply Generation:** Generate professional email replies.
- **Editable Replies:** Review and edit AI-generated replies.
- **Download Replies:** Download generated replies as text files.
- **Manual Email Input:** Process emails without connecting Gmail.

## 🧠 Agentic AI Workflow

The application uses LangGraph to manage a conditional AI workflow.

1. **Input:** Receives email information from Gmail or manual input.
2. **Task Selection:** Identifies the task selected by the user.
3. **Conditional Routing:** LangGraph routes the task to the appropriate processing node.
4. **AI Processing:** Google Gemini performs the selected task.
5. **Output:** Displays the result for the user to review.

The workflow supports three processing paths:

- Email Classification
- Email Summarization
- Professional Reply Generation

## 🛠️ Technologies Used

| Technology     | Purpose                                        |
| -------------- | ---------------------------------------------- |
| Python         | Core programming language                      |
| Streamlit      | User interface                                 |
| LangGraph      | Workflow orchestration and conditional routing |
| Google Gemini  | AI-powered email processing                    |
| Gmail API      | Gmail integration                              |
| LangChain      | Integration with the Gemini language model     |
| Git and GitHub | Version control and project hosting            |

## 📂 Project Structure

Smart-AI-Email-Assistant/
│
├── agent/
│ ├── email_agent.py
│ ├── tools.py
│ └── workflow.py
│
├── gmail/
│ ├── gmail_service.py
│ └── **init**.py
│
├── utils/
│ └── email_parser.py
│
├── app.py
├── config.py
├── requirements.txt
├── .gitignore
└── README.md

## ⚙️ Installation and Setup

### 1. Clone the repository

git clone https://github.com/smritibhandari1/Smart-AI-Email-Assistant.git

### 2. Navigate to the project folder

cd Smart-AI-Email-Assistant

### 3. Create and activate the Conda environment

conda create -n email_agent python=3.13
conda activate email_agent

### 4. Install dependencies

pip install -r requirements.txt

### 5. Configure environment variables

Create a `.env` file and add your Gemini API key:

GEMINI_API_KEY=your_gemini_api_key

### 6. Configure Gmail API

- Enable Gmail API in Google Cloud Console.
- Configure OAuth credentials.
- Save the downloaded credentials as `credentials.json` in the project root.

### 7. Run the application

streamlit run app.py
 
 ## ⚠️ Current Limitations

- Gmail integration currently supports reading emails only.
- AI-generated replies are not automatically sent or saved as Gmail drafts.
- AI-generated results should be reviewed by a human before use.
- The application follows a predefined workflow rather than fully autonomous goal-setting.

## 🎯 Project Objective

This project demonstrates how Large Language Models (LLMs), API integration, and workflow orchestration can be combined to build a practical AI-powered email assistant.

## 👩‍💻 Developer

Developed as an Agentic AI learning and portfolio project.