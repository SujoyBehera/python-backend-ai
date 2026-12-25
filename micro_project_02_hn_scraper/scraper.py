import requests
from bs4 import BeautifulSoup

BASE_URL = "https://news.ycombinator.com/news"
HEADERS = {
    "User-Agent": "SujoyBackendLab/1.0 (+https://github.com/SujoyBehera/python-backend-ai)"
}


def scrape_hn_page(page: int = 1, timeout: float = 5.0) -> list[dict]:
    """Fetch and parse one page of Hacker News stories into structured dicts."""
    resp = requests.get(
        BASE_URL,
        params={"p": page},
        headers=HEADERS,
        timeout=timeout,
    )
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "html.parser")
    stories: list[dict] = []

    for row in soup.select("tr.athing"):
        link_tag = row.select_one("span.titleline > a")
        if link_tag is None:
            continue

        title = link_tag.get_text(strip=True)
        href = link_tag.get("href", "")

        # Edge Case 1: Internal "Ask HN" / "Show HN" posts use relative links like "item?id=..."
        if not href.startswith("http"):
            url = f"https://news.ycombinator.com/{href.lstrip('/')}"
        else:
            url = href

        rank_tag = row.select_one("span.rank")
        rank_text = rank_tag.get_text(strip=True).rstrip(".") if rank_tag else "0"
        rank = int(rank_text) if rank_text.isdigit() else 0

        # Edge Case 2: Points live in the NEXT <tr> sibling, and Job posts have NO <span class="score">
        subtext_row = row.find_next_sibling("tr")
        score_tag = subtext_row.select_one("span.score") if subtext_row else None
        if score_tag:
            points = int(score_tag.get_text(strip=True).split()[0])
        else:
            points = 0

        stories.append({
            "rank": rank,
            "title": title,
            "url": url,
            "points": points,
        })

    return stories


if __name__ == "__main__":
    page1_stories = scrape_hn_page(page=1)
    print(f"Scraped {len(page1_stories)} stories from Hacker News Page 1:\n")
    for story in page1_stories[:5]:
        print(f"#{story['rank']} ({story['points']} pts) {story['title']}")
        print(f"   -> {story['url']}")

    assert len(page1_stories) > 0, "Expected at least 1 story on Page 1"
    assert all(s["url"].startswith("http") for s in page1_stories), "Found broken relative URL!"
    assert all(isinstance(s["points"], int) for s in page1_stories), "Points must be int!"
    print("\nDay 13.1 Live HTML Scraper Passed All Assertions!")
