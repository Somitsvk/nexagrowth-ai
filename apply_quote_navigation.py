from pathlib import Path
import re

root = Path(__file__).resolve().parent
pages = ["index.html", "services.html", "about.html", "portfolio.html", "pricing.html", "contact.html", "404.html"]
nav_link = '<a href="quote.html" class="">Get a Quote</a>'

for filename in pages:
    path = root / filename
    if not path.exists():
        print(f"SKIP (not found): {filename}")
        continue
    html = path.read_text(encoding="utf-8")
    if 'href="quote.html"' not in html:
        html, count = re.subn(
            r'(<a href="pricing\.html"[^>]*>.*?</a>)',
            lambda match: match.group(1) + nav_link,
            html,
            count=1,
            flags=re.S
        )
        if count == 0:
            print(f"WARNING: Could not locate Pricing navigation in {filename}")
        else:
            path.write_text(html, encoding="utf-8")
            print(f"Updated navigation: {filename}")
    else:
        print(f"Already updated: {filename}")

pricing = root / "pricing.html"
if pricing.exists():
    html = pricing.read_text(encoding="utf-8")
    cta = '<div class="content-narrow" style="margin-top:35px;text-align:center"><a class="btn" href="quote.html">Build My Project Estimate ↗</a></div>'
    if "Build My Project Estimate" not in html:
        marker = '<div class="content-narrow" style="margin-top:35px">'
        if marker in html:
            html = html.replace(marker, cta + marker, 1)
            pricing.write_text(html, encoding="utf-8")
            print("Added estimator CTA to pricing.html")
        else:
            print("WARNING: Pricing CTA insertion point not found; add the link manually.")
    else:
        print("Pricing estimator CTA already exists.")

print("\\nDone. README.md was not changed.")
print("Upload the updated HTML files and quote.html to the repository root.")
