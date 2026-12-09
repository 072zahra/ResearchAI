
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse


class WebExtractor:

    def __init__(self):
        self.headers = {
            "User-Agent": "ResearchAI/1.0 (educational project)"
        }

    def extract_content(self, url):

        try:
            # Validate URL
            parsed_url = urlparse(url)

            if parsed_url.scheme != "https":
                print("Only HTTPS websites are allowed.")
                return None

            if not parsed_url.hostname:
                print("Invalid URL.")
                return None

            # Download webpage
            response = requests.get(
                url,
                headers=self.headers,
                timeout=20
            )

            response.raise_for_status()

            # Check content type
            if "text/html" not in response.headers.get(
                "Content-Type", ""
            ).lower():
                print("Website does not contain HTML.")
                return None

            # Parse HTML using response encoding
            soup = BeautifulSoup(
                response.content,
                "html.parser"
            )

            # Remove unnecessary elements
            for element in soup.select(
                "script, style, nav, footer, header, aside"
            ):
                element.decompose()

            # Extract title
            title = (
                soup.title.get_text(strip=True)
                if soup.title else "Untitled"
            )

            # Extract main article content
            main_content = (
                soup.find("main")
                or soup.find("article")
                or soup.body
                or soup
            )

            paragraphs = main_content.find_all("p")

            text = "\n".join(
                paragraph.get_text(" ", strip=True)
                for paragraph in paragraphs
            )

            # Clean extracted text
            text = " ".join(text.split())

            if not text:
                print("No readable article text found.")
                return None

            return {
                "title": title,
                "url": url,
                "content": text[:12000]
            }

        except requests.RequestException as error:
            print("Download Error:", error)
            return None

        except Exception as error:
            print("Extraction Error:", error)
            return None


# Test extractor
if __name__ == "__main__":

    extractor = WebExtractor()

    url = "https://en.wikipedia.org/wiki/Artificial_intelligence"

    article = extractor.extract_content(url)

    if article:

        print("\n===== EXTRACTED ARTICLE =====")
        print("\nTitle:", article["title"])
        print("\nURL:", article["url"])
        print("\nContent:\n")
        print(article["content"])
