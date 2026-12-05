import json
import pandas as pd
import matplotlib.pyplot as plt

with open("people.json") as f:
    data = json.load(f)

df = pd.DataFrame(data)

plt.figure()
month_counts = df["birth_month"].value_counts().sort_index()
plt.barh(df["name"], df["age"], color="orange")
plt.title("People and their age", color="green")
plt.xlabel("AGE", color="red")
plt.ylabel("NAME", color="red")
plt.yticks(rotation=40)
plt.show()
