import requests

def fetch_github_user(username: str, timeout: float = 5.0) -> dict:
    try:
        resp = requests.get(f"https://api.github.com/users/{username}",
                            timeout = timeout
                            )
        resp.raise_for_status()
        data = resp.json()
        return {"ok": True, "username": data.get("login"),"public_repos": data.get("public_repos", 0),"error": None}
    except requests.Timeout:
        return {"ok":False, "error": "timeout"}
    except requests.HTTPError:
        if resp.status_code == 404:
            return {"ok": False, "error": "user_not_found"}
        else:
            return {"ok":False,"error": f"https_{resp.status_code}"}
    except (requests.RequestException, ValueError):
        return {"ok": False, "error": "network_or_parse_error"}

if __name__ == "__main__":
    # 1. Happy Path (200 OK)
    res_ok = fetch_github_user("SujoyBehera")
    print("Valid user:", res_ok)
    assert res_ok["ok"] is True
    assert res_ok["username"] == "SujoyBehera"

    # 2. Missing User (404 -> caught via raise_for_status() + HTTPError!)
    res_404 = fetch_github_user("nonexistent-ghost-999888777")
    print("Missing user:", res_404)
    assert res_404 == {"ok": False, "error": "user_not_found"}

    # 3. Real Timeout Simulation (0.0001s = 0.1 milliseconds — faster than light in fiber cables!)
    res_timeout = fetch_github_user("SujoyBehera", timeout=0.0001)
    print("Timeout test:", res_timeout)
    assert res_timeout == {"ok": False, "error": "timeout"}

    print("Day 12 Crash-Proof API Client Passed! ✅")
    

    

