import time

import requests


def fetch_all_repos(username: str,
                    per_page: int = 4,
                    max_pages: int = 5) -> list[str]:
    all_names: list[str] = []
    for page in range(1, max_pages + 1):
        resp = requests.get(
            f"https://api.github.com/users/{username}/repos",
            params={"per_page": per_page, "page": page},
            timeout=5.0,
        )
        resp.raise_for_status()
        page_data = resp.json()
        if not page_data:
            break
        page_names = [repo["name"] for repo in page_data]
        all_names.extend(page_names)
        print(f"pages {page}: fetched {len(page_names)} repos")
    return all_names


def get_with_retry(
    url: str,
    max_retries: int = 3,
    base_delay: float = 0.5,
    timeout: float = 5.0,
) -> requests.Response | None:
    for attempt in range(max_retries):
        try:
            resp = requests.get(url, timeout=timeout)

            if resp.status_code == 429 or resp.status_code >= 500:
                retry_after = resp.headers.get("Retry-After")
                if retry_after:
                    wait_time = float(retry_after)
                else:
                    wait_time = base_delay * (2 ** attempt)

                print(
                    f"Attempt {attempt + 1} got {resp.status_code}, "
                    f"retrying in {wait_time}s..."
                )
                time.sleep(wait_time)
                continue

            return resp
        except (requests.Timeout, requests.ConnectionError):
            wait_time = base_delay * (2 ** attempt)
            print(
                f"Attempt {attempt + 1} network/timeout error, "
                f"retrying in {wait_time}s..."
            )
            time.sleep(wait_time)

    return None


if __name__ == "__main__":
    repos = fetch_all_repos("SujoyBehera", per_page=4, max_pages=5)
    print(f"Total repos collected: {len(repos)}")
    assert len(repos) >= 10
    print("Part 1 Pagination Passed! ✅")

    # 2. Permanent 404 -> returns IMMEDIATELY (0 retries, zero sleep!)
    r404 = get_with_retry("https://api.github.com/users/nonexistent-ghost-999888777")
    assert r404 is not None and r404.status_code == 404
    print("404 returned immediately with 0 retries! ✅")

    # 3. Live Timeout -> watch Exponential Backoff print 0.5s -> 1.0s -> 2.0s and return None!
    r_fail = get_with_retry(
        "https://api.github.com/users/SujoyBehera",
        max_retries=3,
        base_delay=0.5,
        timeout=0.0001,
    )
    assert r_fail is None
    print("Day 13 Pagination & Exponential Backoff Complete! ✅")