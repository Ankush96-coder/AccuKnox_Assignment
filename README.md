# AccuKnox Assignment - Ankush Babar

## Problem Statement 1

| Task | Answer |
|---|---|
| API Data Retrieval and Storage (books API to SQLite) | [task1_books_api_to_sqlite.py](Assignment%201/task1_books_api_to_sqlite.py) |
| Data Processing and Visualization (scores, average, bar chart) | [task2_scores_api_chart.py](Assignment%201/task2_scores_api_chart.py) |
| CSV Data Import to a Database | [task3_csv_to_sqlite.py](Assignment%201/task3_csv_to_sqlite.py) |
| Most complex Python code | https://github.com/Ankush96-coder/rag-docmind |
| Most complex database code | https://github.com/Ankush96-coder/sylmet-ai-agent/blob/main/backend/app/db.py |

More details: [Code_Links.txt](Assignment%201/Code_Links.txt)

### How to run
```bash
cd "Assignment 1"
pip install requests matplotlib

python task1_books_api_to_sqlite.py

# task 2: start the API first in another terminal
python -m http.server 8000
python task2_scores_api_chart.py

python task3_csv_to_sqlite.py
```

## Problem Statement 2

Self rating, LLM chatbot architecture and vector databases:
[Interview_Answers.docx](Assignment%202/Interview_Answers.docx)

## Problem Statement 3

Project I am proud of: **Sylmet - Personal AI Agent**
https://github.com/Ankush96-coder/sylmet-ai-agent

Why it is hard:
1. It is an AI agent, not a normal chatbot. The LLM has to choose the right tool from 28 tools and finish the job step by step.
2. It runs on web (React) and mobile (React Native), and routines like "brief me every morning at 7" run on the server even when the phone is off.
3. It is a full product, not just a demo: login with roles, Free and Pro plans with Razorpay payments, and deployment with Docker, Jenkins and AWS EC2.
