#!/usr/bin/env python3
"""Create a new unlisted "private viewing" page with a long random slug.

Usage:  python3 tools/new_private_page.py "Page title"
Makes   v/<random 24-char slug>/index.html  (noindex, no internal links)
and prints the folder and the live URL. Put the page's photos in that same folder.

Rules for these pages (keep them unlisted):
  - never link to them from any other page, the homepage, stories, nav or build.py
  - never add them to sitemap.xml and never name them in robots.txt
To delete a page later: git rm -r v/<slug> && git commit -m "Remove private page" && push.
"""
import os, secrets, string, sys, html

ALPHABET = string.ascii_lowercase + string.digits
SITE = "https://subirthapa.github.io"

def new_slug(n=24):
    return "".join(secrets.choice(ALPHABET) for _ in range(n))

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow, noarchive">
<meta name="googlebot" content="noindex, nofollow, noarchive">
<meta name="referrer" content="no-referrer">
<title>{title} · Subir Thapa · Private viewing</title>
<link rel="stylesheet" href="/stories/story.css">
</head>
<body>
<article>
  <p class="kicker">Private viewing</p>
  <h1>{title}</h1>
  <!-- intro, figures and note go here -->
</article>
</body>
</html>
"""

def main():
    title = sys.argv[1] if len(sys.argv) > 1 else "Untitled"
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "v")
    while True:
        slug = new_slug()
        path = os.path.join(root, slug)
        if not os.path.exists(path):
            break
    os.makedirs(path)
    with open(os.path.join(path, "index.html"), "w") as f:
        f.write(TEMPLATE.format(title=html.escape(title)))
    print("folder:", os.path.relpath(path))
    print("url:   ", f"{SITE}/v/{slug}/")

if __name__ == "__main__":
    main()
