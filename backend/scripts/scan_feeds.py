from pathlib import Path
import feedparser


def load_feeds(path=None):
    """
    Load RSS feed URLs from a text file.

    By default, this loads:
        backend/app/feeds.txt

    This path is resolved relative to this script's location, so the script
    can be run from different working directories.
    """
    if path is None:
        script_dir = Path(__file__).resolve().parent
        path = script_dir.parent / "app" / "feeds.txt"
    else:
        path = Path(path)

    with path.open("r", encoding="utf-8") as file:
        return [
            line.strip()
            for line in file
            if line.strip() and not line.strip().startswith("#")
        ]


def scan_feed(url):
    feed = feedparser.parse(url)

    print(f"\nFeed: {feed.feed.get('title', url)}")

    for entry in feed.entries[:5]:
        print("Title:", entry.get("title"))
        print("Summary:", entry.get("summary"))
        print("Link:", entry.get("link"))
        print("Published:", entry.get("published", "Unknown"))
        print("-" * 50)


def main():
    feeds = load_feeds()

    for url in feeds:
        scan_feed(url)


if __name__ == "__main__":
    main()