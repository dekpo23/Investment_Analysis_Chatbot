import requests
from bs4 import BeautifulSoup
import time

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Educational RAG Bot)"
}

def scrape_investopedia_article(url: str) -> str:
    response = requests.get(url, headers=HEADERS, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    article = soup.find("article")
    if not article:
        raise ValueError("Could not find <article> tag")

    paragraphs = article.find_all(["p", "li"])

    text = "\n".join(
        p.get_text(strip=True)
        for p in paragraphs
        if len(p.get_text(strip=True)) > 40
    )

    if not text.strip():
        raise ValueError("Article text extracted but empty")

    return text

def save_article(text: str, filename: str):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(text)

INVESTOPEDIA_URLS = [
    "https://www.investopedia.com/terms/v/valueinvesting.asp",
    "https://www.investopedia.com/terms/g/growthinvesting.asp",
]

for url in INVESTOPEDIA_URLS:
    try:
        text = scrape_investopedia_article(url)
        filename = url.split("/")[-1].replace(".asp", ".txt")
        save_article(text, filename)
        time.sleep(3)  # ⏳ be polite
    except Exception as e:
        print(f"Failed for {url}: {e}")



# url = "https://www.investopedia.com/terms/v/valueinvesting.asp"

# content = scrape_investopedia_article(url)
# print(content[:500])

# with open("investopedia.txt", "w", encoding="utf-8") as f:
#     f.write(content)


