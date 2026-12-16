# Exercises: Day 20
import os, statistics, json
import requests
from dotenv import load_dotenv

load_dotenv()

# 1
url = "http://www.gutenberg.org/files/1112/1112-0.txt"
print(f"Reading data from {url} ...")
response = requests.get(url)
text = response.text
words = text.split()
if response.status_code == 200:
    frequency_counter = {}
    for word in words:
        frequency_counter[word] = frequency_counter.get(word, 0) + 1
    most_frequent = sorted(frequency_counter.items(), key=lambda x: x[1], reverse=True)[
        :10
    ]
    print("The 10 most frequent words in Romeo and Juliet")
    print("\n".join(f"{word} - {count}" for word, count in most_frequent))


# 2
url = "https://api.thecatapi.com/v1/breeds"
print(f"Fetching from {url}...")
api_key = os.getenv("cat_api_key")
if not api_key:
    raise RuntimeError("TheCatAPI is not set")

response = requests.get(url, headers={"X-api-key": api_key})
text = json.dumps(response.json(), indent=4)
text = response.json()

# i
weights = []
mins = []
maxs = []

for cats in text:
    weight = cats.get("weight", {}).get("metric")
    weights.append(weight)

    parts = weight.split("-")
    if len(parts) != 2:
        continue

    try:
        low, high = map(float, parts)
    except ValueError:
        continue

    mins.append(low)
    maxs.append(high)

min = min(mins)
max = max(maxs)
mean = statistics.mean(mins + maxs)
median = statistics.median(mins + maxs)
stdev = statistics.stdev(mins + maxs)

print("Cat's Weight in Metric Units")
print(f"min: {min}")
print(f"max: {max}")
print(f"mean: {mean:.2f}")
print(f"median: {median}")
print(f"standard deviation: {stdev:.2f}")
