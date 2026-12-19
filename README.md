# AccuKnox Assignment

Name: Ankush Babar

This repo has my answers for all 3 problem statements.

## Assignment 1

Python tasks are in the `Assignment 1` folder.

1. Books API to SQLite - `task1_books_api_to_sqlite.py`
2. Student scores, average and bar chart - `task2_scores_api_chart.py`
3. CSV file to SQLite - `task3_csv_to_sqlite.py`

4. Send a link to the most complex Python code you have written - https://github.com/Ankush96-coder/rag-docmind
5. Send a link to the most complex database code you have written - https://github.com/Ankush96-coder/swaad-food-delivery/tree/main/app

(Details for 4 and 5 are in `Assignment 1/Code_Links.txt`)

To run:

```
pip install requests matplotlib
python task1_books_api_to_sqlite.py
python task3_csv_to_sqlite.py
```

For task 2, first start the API in another terminal with `python -m http.server 8000`, then run `python task2_scores_api_chart.py`.

## Assignment 2

My answers are in `Assignment 2/Interview_Answers.docx` (self rating, LLM chatbot architecture and vector databases).

## Assignment 3

Project I am proud of: Swaad - Food Delivery App

https://github.com/Ankush96-coder/swaad-food-delivery

Why it is hard:
1. The order status can move only one step at a time (Placed, Preparing, Out for delivery, Delivered or Cancelled), so a wrong status change is blocked.
2. When an order is placed, the order is saved and the cart is cleared in one database transaction, and item price is saved at order time so old orders do not change.
3. It has JWT login with customer and admin roles, one cart can have food from only one restaurant, and I tested it with 15 API tests.
