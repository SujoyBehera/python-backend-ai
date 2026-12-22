import requests


def inspect_github_http() -> None:
    resp = requests.get("https://api.github.com/users/SujoyBehera/repos", 
                        params={"per_page": 2, "sort": "created"},
                        timeout = 5
                        
    )
    assert resp.status_code == 200
    print("Final URL:", resp.url)
    print("Rate-limit remaining:", resp.headers.get("X-RateLimit-Remaining"))
    repos = resp.json()
    print("my last 2 repos:", [r["name"] for r in repos])

    resp404 = requests.get("https://api.github.com/users/nonexistent-ghost-999888777", timeout = 5)
    assert resp404.status_code == 404

    resp401 = requests.get("https://api.github.com/user", timeout = 5)
    assert resp401.status_code == 401
    print(repos[0]["language"])
    print("Day11 Https Lab done!")




if __name__ == "__main__":
    inspect_github_http()
   