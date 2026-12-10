"""Step 1: plain-HTTP access probe (robots.txt, home, a listing page) for each source."""
import sys
from common import get, jsonld_blocks
day = sys.argv[1]
URLS = {
  "noon": ["https://www.noon.com/robots.txt", "https://www.noon.com/uae-en/", "https://www.noon.com/uae-en/electronics-and-mobiles/"],
  "virgin": ["https://www.virginmegastore.ae/robots.txt", "https://www.virginmegastore.ae/en", "https://www.virginmegastore.ae/en/electronics-accessories/c/n01"],
  "centrepoint": ["https://www.centrepointstores.com/robots.txt", "https://www.centrepointstores.com/ae/en/", "https://www.centrepointstores.com/ae/en/c/beauty"],
}
for src, urls in URLS.items():
    for i, u in enumerate(urls):
        st, body, err = get(u, day, src, save_as=f"probe_{i}.html")
        print(src, u, st, len(body), err[:100], "jsonld:", len(jsonld_blocks(body)), body[:150].replace("\n"," ") if st and st!=200 else "")
