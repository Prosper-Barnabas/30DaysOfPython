import requests
import csv
from bs4 import BeautifulSoup
from urllib.parse import urljoin

books_list = []
current_url = "https://books.toscrape.com/"

while current_url:
    print(f"Fetching content from {current_url} ...")
    response = requests.get(current_url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.content, "html.parser")
    books = soup.find_all("li", class_="col-xs-6 col-sm-4 col-md-3 col-lg-3")

    for book in books:
        title_heading = book.find("h3")
        title_link = title_heading.find("a") if title_heading else None
        title = title_link.get("title", "") if title_link else ""

        price_text = book.find("p", class_="price_color")
        price = price_text.get_text(strip=True) if price_text else ""

        rating_element = book.find("p", class_="star-rating")
        rating = rating_element["class"][-1] if rating_element else ""

        books_list.append(
            {
                "title": title,
                "price": price,
                "rating": rating,
            }
        )

    next_link = soup.select_one("li.next a")
    next_href = next_link.get("href") if next_link else None
    if isinstance(next_href, str) and next_href:
        current_url = urljoin(current_url, next_href)
    else:
        current_url = None

headers = ["Book Title", "Price", "Rating"]

with open("books.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=headers)
    writer.writeheader()

    for book in books_list:
        writer.writerow(
            {
                "Book Title": book.get("title", ""),
                "Price": book.get("price", ""),
                "Rating": book.get("rating", ""),
            }
        )

print(f"Saved {len(books_list)} books to books.csv")

# practice on dynamic sites
url = "https://tjapi.timesjobs.com/search/api/v1/search/jobs/list"
print(f"Fetching Job content from {url} ...")

headers = {"User-Agent": "Windows NT 10.0; Win64; x64 Chrome/119.0.0.0"}
payload = {
    "keyword": '"python",',
    "location": "",
    "experience": "",
    "page": "1",
    "size": "10",
    "jobFunctions": [],
    "company": "",
    "industry": "",
    "functionAreaId": "",
    "jobFunction": "",
}
response = requests.post(
    url, json=payload, headers=headers
)  # use post and get the payload from the headers

if response.status_code == 200:
    data = response.json()

    header = ["title", "company", "experience", "location"]
    with open("jobs.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=header)
        writer.writeheader()
        for job in data.get("jobs", {}):
            row = {
                "title": job.get("title", ""),
                "company": job.get("company", ""),
                "experience": job.get("experienceFrom", ""),
                "location": job.get("location", ""),
            }
            writer.writerow(row)

print(f"Saved jobs to jobs.csv")
