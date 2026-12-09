\# Multi\-Tool Autonomous AI Agent
\#\# Datheon Internship — Task 3
An interactive AI agent developed using \*\*Python, LangChain, and Google Gemini\*\* that automatically selects and executes tools to solve user queries.
\#\# Project Overview
The agent understands natural-language questions and decides whether to calculate, search the web, read local documents, or combine multiple tools.
It provides a command-line interface with conversation history and tool-execution logs.
\#\# Key Features
\- Natural\-language interaction using Google Gemini
\- Autonomous tool selection with LangChain
\- Calculator for arithmetic operations
\- Web search using DDGS
\- Restricted local file reader for \`\.txt\` and \`\.md\` files
\- Multi\-step tool execution
\- Conversation history within a terminal session
\- \`clear\` command to reset history and clear the terminal display
\- \`exit\` command to stop the application
\- Tool execution logs for debugging
\- Basic API error handling
\#\# Technology Stack
\| Component \| Technology \|
\|\-\-\-\|\-\-\-\|
\| Programming Language \| Python 3\.12 \|
\| Language Model \| Google Gemini \|
\| Agent Framework \| LangChain \|
\| Web Search \| DDGS \|
\| Environment Variables \| python\-dotenv \|
\| Interface \| Command\-line application \|
\#\# Project Structure
\`\`\`text
Task 3 Multi-Tool Autonomous AI Agent/
├── documents/
│ └── python\_notes.txt
├── tools.py
├── web\_tool.py
├── file\_tool.py
├── agent.py
├── interactive\_agent.py
├── main.py
├── test\_file.py
├── test\_search.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
\`\`\`
\#\# Installation and Setup
\#\#\# 1\. Clone the repository
\`\`\`bash
git clone https://github.com/Akash33882/Datheon-Intership-Projects.git
\`\`\`
Navigate to the Task 3 project directory.
\#\#\# 2\. Create a Python environment
\`\`\`powershell
py -3.12 -m venv .venv312
\`\`\`
\#\#\# 3\. Activate the environment
\`\`\`powershell
.\\.venv312\\Scripts\\Activate.ps1
\`\`\`
\#\#\# 4\. Install dependencies
\`\`\`powershell
python -m pip install -r requirements.txt
\`\`\`
\#\#\# 5\. Configure Gemini
Copy \`.env.example\` to a new \`.env\` file and add your own Gemini API key.
\`\`\`dotenv
GEMINI\_API\_KEY=YOUR\_API\_KEY\_HERE
GEMINI\_CHAT\_MODEL=gemini-3.5-flash-lite
\`\`\`
Use a Gemini model that is available to your API project and supports tool calling.
\#\#\# 6\. Run the application
\`\`\`powershell
python interactive\_agent.py
\`\`\`
\#\# Example Questions
\*\*Calculator\*\*
\> Calculate 45 multiplied by 12\.
\*\*Web Search\*\*
\> Search the web for the official Python documentation\.
\*\*File Reader\*\*
\> Read python\_notes\.txt and explain lists and tuples\.
\*\*Multi-Tool Query\*\*
\> Read python\_notes\.txt\, count its topics\, multiply the count by 10\, and search for the official Python documentation\.
\#\# Application Commands
\| Command \| Action \|
\|\-\-\-\|\-\-\-\|
\| \`clear\` \| Reset conversation memory and clear terminal display \|
\| \`exit\` \| Close the application \|
\#\# Security
\- Local file access is restricted to the \`documents\` directory\.
\- Only \`\.txt\` and \`\.md\` files can be read\.
\- File size and returned text are limited\.
\- Attempts to access files outside the approved directory are rejected\.
\- API keys remain in the local \`\.env\` file and must never be uploaded\.
\- File contents provided to the AI may be transmitted to the Gemini API\.
\#\# Limitations
\- Internet access is required for Gemini and web search\.
\- API rate limits and server availability may affect responses\.
\- Web search results may be incomplete\.
\- Conversation history is stored in memory and is lost when the program exits\.
\- AI\-generated answers should be checked for accuracy\.
\#\# Learning Outcomes
\- Developed custom Python tools for AI agents
\- Integrated Gemini with LangChain
\- Implemented autonomous tool selection
\- Coordinated calculator\, web search and file\-reading tools
\- Managed conversation history
\- Added basic security restrictions and error handling
\#\# Developer
\*\*Akash CN\*\*
B.E. Artificial Intelligence and Data Science
GitHub: https://github.com/Akash33882
Developed as part of Datheon Internship — Task 3.

