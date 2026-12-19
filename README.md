# AccuKnox Assignment - Ankush Babar

## Problem Statement 1

| Task | Answer |
|---|---|
| API Data Retrieval and Storage (books API to SQLite) | [task1_books_api_to_sqlite.py](Assignment%201/task1_books_api_to_sqlite.py) |
| Data Processing and Visualization (scores, average, bar chart) | [task2_scores_api_chart.py](Assignment%201/task2_scores_api_chart.py) |
| CSV Data Import to a Database | [task3_csv_to_sqlite.py](Assignment%201/task3_csv_to_sqlite.py) |
| Most complex Python code | https://github.com/Ankush96-coder/rag-docmind |
| Most complex database code | https://github.com/Ankush96-coder/swaad-food-delivery/tree/main/app |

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

Project I am proud of: **Swaad - Food Delivery App** (Python, FastAPI, SQLite)
https://github.com/Ankush96-coder/swaad-food-delivery

Why it is hard:
1. The order has a full life cycle (Placed -> Preparing -> Out for delivery -> Delivered / Cancelled), and the code allows only the correct next step, so a wrong status change is blocked.
2. Placing an order must be safe: the order is created and the cart is emptied in one database transaction, and the name and price of each item are saved at order time so later menu changes do not change old orders.
3. It has two roles with JWT login (customer and admin), a rule that one cart can have food from only one restaurant, and a professional layered structure (routers, services, repositories, models) tested with 15 API tests.
