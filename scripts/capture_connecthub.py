"""Capture the ConnectHub home page for the profile README.

Marketing figures (user counts and similar claims) are hidden before the
screenshot, so the image shows the product only. If any of them cannot be
found, the script fails instead of publishing an unreviewed image.
"""

from pathlib import Path

from playwright.sync_api import sync_playwright

URL = "https://connecthub.love/"
OUT = Path(__file__).resolve().parents[1] / "images" / "connecthub.png"

# (text to find, how many parent elements up to hide)
HIDE = [
    ("found love this week", 1),
    ("Loved by", 2),
    ("100% real profiles", 3),
]

HIDE_JS = """
(rules) => rules.map(([text, up]) => {
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let node;
  while ((node = walker.nextNode())) {
    if (node.textContent.includes(text)) {
      let el = node.parentElement;
      for (let i = 0; i < up && el; i++) el = el.parentElement;
      if (!el) return false;
      el.style.visibility = "hidden";
      return true;
    }
  }
  return false;
})
"""


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1440, "height": 900})
        page.goto(URL, wait_until="networkidle")
        page.wait_for_timeout(3000)
        hidden = page.evaluate(HIDE_JS, [list(rule) for rule in HIDE])
        missing = [text for (text, _), ok in zip(HIDE, hidden) if not ok]
        if missing:
            raise SystemExit(f"Could not hide: {missing}. Page changed; review before publishing.")
        page.wait_for_timeout(500)
        page.screenshot(path=OUT)
        browser.close()
    print(f"wrote {OUT} ({OUT.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
