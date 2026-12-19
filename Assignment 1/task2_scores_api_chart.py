# Task 2: Fetch student scores from API, find average, and make bar chart
# First start the API in another terminal:  python -m http.server 8000

import requests
import matplotlib.pyplot as plt

# 1. Fetch data from API
url = "http://localhost:8000/students.json"
response = requests.get(url)
students = response.json()

# 2. Calculate average score
names = []
scores = []

for student in students:
    names.append(student["name"])
    scores.append(student["score"])

average = sum(scores) / len(scores)
print("Average score:", average)

# 3. Create bar chart
plt.bar(names, scores)
plt.axhline(average, color="red", linestyle="--", label="Average")
plt.title("Student Test Scores")
plt.xlabel("Students")
plt.ylabel("Scores")
plt.legend()
plt.show()
