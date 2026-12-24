import requests
import json
from bs4 import BeautifulSoup


# 1
current_url = "https://www.bu.edu/president/boston-university-facts-stats/"
response = requests.get(current_url)
response.raise_for_status()

soup = BeautifulSoup(response.content, "html.parser")

group_titles = soup.find_all("h4", class_="stat-group-title")

stats = {}

for group_title in group_titles:
    group_name = group_title.get_text(strip=True)
    stats_container = group_title.find_next_sibling(["div", "ul"])
    group_stats = {}

    if stats_container:
        if stats_container.name == "div":
            elements = stats_container.find_all("article", class_="bu-stat-single")
            for element in elements:
                name = element.find('h3', class_="bu-stat-title")
                name_text = name.get_text(strip=True) if name else ""
                value_div = element.find('div', class_="bu-stat-value-container")
                value_span = value_div.find_all('span', class_="bu-stat-value-field") if value_div else []
                value_text = "".join(value.get_text(strip=True) for value in value_span)
                group_stats[name_text] = value_text
        else:
            elements = stats_container.find_all("li")
            for element in elements:
                name_span = element.find('span', class_="stat-label")
                name_text = name_span.get_text(strip=True) if name_span else ""
                value_span = element.find("span", class_="stat-figure")
                value_text = value_span.get_text(strip=True) if value_span else ""
                group_stats[name_text] = value_text

        stats[group_name] = group_stats

with open('bu-stats.json', 'w') as f:
    f.write(json.dumps(stats, indent=4))

print("Saved Boston University Stats to bu-stats.json")

# 3
wiki_url = "https://en.wikipedia.org/wiki/List_of_presidents_of_the_United_States"

response = requests.get(wiki_url)
print(response.status_code) # returns 403

print(response.content)
