# Exercises: Day 20
import os
from statistics import mean, median, stdev
import requests
from dotenv import load_dotenv
from bs4 import BeautifulSoup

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
    print("\nThe 10 most frequent words in Romeo and Juliet")
    print("\n".join(f"{word} - {count}" for word, count in most_frequent))


# 2
url = "https://api.thecatapi.com/v1/breeds"
print(f"\nFetching from {url}...")
api_key = os.getenv("cat_api_key")
if not api_key:
    raise RuntimeError("TheCatAPI is not set")

response = requests.get(url, headers={"X-api-key": api_key})
cats = response.json()

# i
weight_mins = []
weight_maxs = []

for cat in cats:
    weight = cat.get("weight", {}).get("metric")

    parts = weight.split("-")
    if len(parts) != 2:
        continue

    try:
        low, high = map(float, parts)
    except ValueError:
        continue

    weight_mins.append(low)
    weight_maxs.append(high)

min_weight = min(weight_mins)
max_weight = max(weight_maxs)
mean_weight = mean(weight_mins + weight_maxs)
median_weight = median(weight_mins + weight_maxs)
stdev_weight = stdev(weight_mins + weight_maxs)

print("\nCat's Weight in Metric Units")
print(f"min: {min_weight}")
print(f"max: {max_weight}")
print(f"mean: {mean_weight:.2f}")
print(f"median: {median_weight}")
print(f"standard deviation: {stdev_weight:.2f}")

# ii
lifespan_mins = []
lifespan_maxs = []
for cat in cats:
    lifespan = cat.get("life_span", {})

    parts = lifespan.split("-")
    if len(parts) == 1:
        low = float(parts[0])
        lifespan_mins.append(low)
    else:
        low, high = map(float, parts)
        lifespan_mins.append(low)
        lifespan_maxs.append(high)

min_lifespan = min(lifespan_mins)
max_lifespan = max(lifespan_maxs)
mean_lifespan = mean(lifespan_mins + lifespan_maxs)
median_lifespan = median(lifespan_mins + lifespan_maxs)
stdev_lifespan = stdev(lifespan_mins + lifespan_maxs)

print("\nCat's Lifespan in Years")
print(f"min: {min_lifespan}")
print(f"max: {max_lifespan}")
print(f"mean: {mean_lifespan:.2f}")
print(f"median: {median_lifespan}")
print(f"standard deviation: {stdev_lifespan:.2f}")

# iii
print("\nFrequency table of Countries and the total Number of Breeds")
frequency_table = {}

for cat in cats:
    country = cat["origin"]
    frequency_table[country] = frequency_table.get(country, 0) + 1

print("\n".join(f"{key} - {val}" for key, val in frequency_table.items()))

# 3
url = "https://api.apilayer.net/countrylayer/v2/all"
api_key = os.getenv("country_api_key")
if not api_key:
    raise RuntimeError("The Country API is not set")

response = requests.get(url, params={"access_key": api_key})
countries = response.json()

# incomplete API cause I'm on the free plan

# 4
url = "https://archive.ics.uci.edu/datasets"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")
