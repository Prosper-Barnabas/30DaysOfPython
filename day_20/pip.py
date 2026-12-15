# Exercises: Day 20
import requests

# 1
url = "http://www.gutenberg.org/files/1112/1112-0.txt"
print(f"Reading data from {url} ...")
response = requests.get(url)
text = response.text
words = text.split()


def ten_most_frequent_words(words):
    frequency_counter = {}

    for word in words:
        frequency_counter[word] = frequency_counter.get(word, 0) + 1

    most_frequent = sorted(frequency_counter.items(), key=lambda x: x[1], reverse=True)[
        :10
    ]

    return "\n".join(f"{word} - {count}" for word, count in most_frequent)


print("The 10 most frequent words in Romeo and Juliet")
print(ten_most_frequent_words(words))
