def show_live_matches():
    print("🏏 Displaying live matches...")
# live_matches.py
import requests
from bs4 import BeautifulSoup

URL = "https://www.cricbuzz.com/cricket-match/live-scores"

def fetch_live_matches():
    """Scrape live matches from Cricbuzz."""
    try:
        response = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"})
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        matches = []
        for match_div in soup.select(".cb-col.cb-col-100.cb-ltst-wgt-hdr"):
            try:
                title = match_div.select_one(".cb-col.cb-col-100.cb-ltst-wgt-hdr").get_text(strip=True)
                teams = match_div.select(".cb-col.cb-col-100.cb-scr-wll-chvrn.cb-bg-white")
                if not teams:
                    continue

                for t in teams:
                    team_text = t.get_text(" ", strip=True)
                    matches.append({"title": title, "details": team_text})
            except Exception as e:
                continue

        return matches

    except Exception as e:
        print(f"Error: {e}")
        return []


def display_live_matches():
    """Display matches in console."""
    matches = fetch_live_matches()
    if not matches:
        print("⚠️ No live matches at the moment.")
        return

    print("\n🏏 Live Cricket Matches\n" + "-" * 50)
    for m in matches:
        print(f"📌 {m['title']}")
        print(f"➡️  {m['details']}")
        print("-" * 50)


if __name__ == "__main__":
    display_live_matches()
