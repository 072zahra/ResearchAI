
import requests


class WebSearch:

    def __init__(self, max_results=5):
        self.max_results = max_results

    def search_web(self, query):

        try:
            url = "https://en.wikipedia.org/w/api.php"

            params = {
                "action": "query",
                "list": "search",
                "srsearch": query,
                "srlimit": self.max_results,
                "format": "json"
            }

            response = requests.get(
                url,
                params=params,
                headers={
                    "User-Agent": "ResearchAI/1.0 (educational research project)"
                },
                timeout=20
            )

            response.raise_for_status()

            data = response.json()

            research_sources = []

            results = data["query"]["search"]

            for result in results:

                page_title = result["title"]

                source = {
                    "title": page_title,
                    "url": (
                        "https://en.wikipedia.org/wiki/"
                        + page_title.replace(" ", "_")
                    ),
                    "description": result["snippet"]
                }

                research_sources.append(source)

            return research_sources

        except requests.RequestException as error:
            print(f"Search Error: {error}")
            return []

        except (KeyError, ValueError) as error:
            print(f"Response Error: {error}")
            return []


if __name__ == "__main__":

    searcher = WebSearch()

    query = "Applications of AI in cybersecurity"

    results = searcher.search_web(query)

    print("\n===== RESEARCH SEARCH RESULTS =====\n")

    if not results:
        print("No results found.")

    for index, result in enumerate(results, start=1):

        print(f"\nResult {index}")
        print("Title:", result["title"])
        print("URL:", result["url"])
        print("Description:", result["description"])
