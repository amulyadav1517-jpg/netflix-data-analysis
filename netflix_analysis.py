import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("netflix_data.csv")

type_count = data["Type"].value_counts()

print("Count of Movies and TV Shows:")
print(type_count)

type_count.plot(kind="bar")
plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Type")
plt.ylabel("Count")
plt.show()
