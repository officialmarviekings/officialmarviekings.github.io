
import os
import html
import glob
import markdown
from datetime import datetime

SITE = "https://marviekings.com.ng"

POSTS = sorted(glob.glob("content/blog/*.md"))

urls = [
    "/",
    "/pulpit/",
    "/page/",
    "/page/blog/",
    "/courtroom/",
    "/code/"
]

cards = []

for path in POSTS:

    with open(path, encoding="utf-8") as file:
        text = file.read()

    parts = text.split("---", 2)

    if len(parts) < 3:
        continue

    meta = {}

    for line in parts[1].strip().splitlines():

        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"')

    if meta.get("draft", "").lower() == "true":
        continue

    slug = os.path.basename(path)[:-3]

    title = meta.get("title", slug)
    date = meta.get("date", "")

    try:
        display_date = datetime.strptime(
            date, "%Y-%m-%d"
        ).strftime("%d %b %Y")

    except ValueError:
        display_date = date

    category = meta.get("category", "Reflections")
    excerpt = meta.get("excerpt", "")
    cover = meta.get("cover", "")

    body = markdown.markdown(parts[2].strip())

    url = f"/page/blog/{slug}/"

    urls.append(url)

    cards.append((
        date,
        f'<a class="card" href="{url}">'
        f'<small>{html.escape(category)} · {html.escape(display_date)}</small>'
        f'<h2>{html.escape(title)}</h2>'
        f'<p>{html.escape(excerpt)}</p>'
        f'<strong>Read article →</strong>'
        f'</a>'
    ))

    cover_html = (
        f'<img src="{html.escape(cover, quote=True)}" '
        f'style="width:100%;border-radius:24px;margin:26px 0">'
        if cover else ""
    )

    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">

<title>{html.escape(title)} | Marvie Kings</title>

<meta name="description" content="{html.escape(excerpt, quote=True)}">
<meta property="og:image" content="https://marviekings.com.ng/marvie.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{SITE}{url}">

<meta property="og:title" content="{html.escape(title, quote=True)}">
<meta property="og:description" content="{html.escape(excerpt, quote=True)}">
<meta property="og:type" content="article">

<link rel="icon" href="/445285.png">

<link href="https://fonts.googleapis.com/css2?family=Marcellus&family=Manrope:wght@400;600;800&display=swap" rel="stylesheet">

<style>
body{{
    margin:0;
    font-family:Manrope,sans-serif;
    background:#15191F;
    color:#fff;
    line-height:1.8;
}}

header{{
    padding:24px;
    display:flex;
    justify-content:space-between;
    align-items:center;
}}

header img{{
    height:52px;
}}

header a{{
    color:#fff;
    text-decoration:none;
    letter-spacing:.24em;
    font-size:12px;
    text-transform:uppercase;
}}

main{{
    max-width:900px;
    margin:auto;
    padding:50px 24px 90px;
}}

.eyebrow{{
    color:#C8F135;
    letter-spacing:.32em;
    font-size:11px;
    font-weight:800;
    text-transform:uppercase;
}}

h1{{
    font-family:Marcellus,serif;
    font-weight:400;
    font-size:clamp(44px,10vw,80px);
    line-height:1.05;
    margin:16px 0;
}}

.meta{{
    color:#C3CBD3;
}}

.article{{
    font-size:18px;
    color:#E6EBEF;
}}

.article img{{
    max-width:100%;
    border-radius:18px;
}}

.actions{{
    display:flex;
    gap:12px;
    flex-wrap:wrap;
    margin-top:44px;
    padding-top:28px;
    border-top:1px solid rgba(255,255,255,.16);
}}

button,.btn{{
    background:#C8F135;
    color:#15191F;
    border:0;
    border-radius:999px;
    padding:14px 24px;
    font-weight:800;
    font-family:inherit;
    cursor:pointer;
    text-decoration:none;
}}

.btn{{
    background:transparent;
    color:#fff;
    border:1px solid rgba(255,255,255,.35);
}}

.eyebrow::after{{
    content:"";
    display:block;
    width:54px;
    height:3px;
    background:#2E6BFF;
    margin-top:12px;
    border-radius:99px;
}}

.article a{{
    color:#6EA8FF;
}}

.article blockquote{{
    border-left:3px solid #2E6BFF;
    margin-left:0;
    padding-left:20px;
}}
</style>

</head>

<body>

<header>
    <a href="/">
        <img src="/445285.png" alt="Marvie Kings">
    </a>

    <a href="/page/blog/">← Blogs</a>
</header>

<main>

    <p class="eyebrow">{html.escape(category)}</p>

    <h1>{html.escape(title)}</h1>

    <p class="meta">{html.escape(display_date)} · Marvie Kings</p>

    {cover_html}

    <article class="article">
        {body}
    </article>

    <div class="actions">
        <button id="share">Share article</button>
        <a class="btn" href="/page/blog/">← All blogs</a>
    </div>

    <div id="comments"></div>

    <script type="module" src="/comments.js"></script>

</main>

<script>
document.getElementById('share').onclick = function() {{
    if (navigator.share) {{
        navigator.share({{
            title: document.title,
            url: location.href
        }});
    }} else {{
        navigator.clipboard.writeText(location.href);
        this.textContent = 'Link copied ✓';
    }}
}};
</script>

</body>
</html>'''

    os.makedirs(f"page/blog/{slug}", exist_ok=True)

    with open(
        f"page/blog/{slug}/index.html",
        "w",
        encoding="utf-8"
    ) as file:
        file.write(page)


# Sort articles by publication date
cards.sort(reverse=True)


# Build the blog listing page
listing = f'''<!DOCTYPE html>
<html lang="en">
<head>

<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">

<title>Blogs | Marvie Kings</title>

<meta name="description" content="Articles and reflections by Marvie Kings on faith, life, law and becoming.">

<link rel="canonical" href="{SITE}/page/blog/">
<link rel="icon" href="/445285.png">

<link href="https://fonts.googleapis.com/css2?family=Marcellus&family=Manrope:wght@400;600;800&display=swap" rel="stylesheet">

<style>

body{{
    margin:0;
    font-family:Manrope,sans-serif;
    background:#15191F;
    color:#fff;
    line-height:1.8;
}}

header{{
    padding:24px;
    display:flex;
    justify-content:space-between;
    align-items:center;
}}

header img{{
    height:52px;
}}

header a{{
    color:#fff;
    text-decoration:none;
    letter-spacing:.24em;
    font-size:12px;
    text-transform:uppercase;
}}

main{{
    max-width:900px;
    margin:auto;
    padding:50px 24px 90px;
}}

.eyebrow{{
    color:#C8F135;
    letter-spacing:.32em;
    font-size:11px;
    font-weight:800;
    text-transform:uppercase;
}}

h1{{
    font-family:Marcellus,serif;
    font-weight:400;
    font-size:clamp(48px,11vw,88px);
    margin:16px 0;
}}

.card{{
    display:block;
    background:#F6F1E7;
    color:#1D232B;
    border-radius:24px;
    padding:30px;
    margin:18px 0;
    text-decoration:none;
    border-top:3px solid #2E6BFF;
}}

.card small{{
    color:#7A8B00;
    font-weight:800;
    letter-spacing:.2em;
    text-transform:uppercase;
    font-size:11px;
}}

.card h2{{
    font-family:Marcellus,serif;
    font-weight:400;
    font-size:34px;
    margin:10px 0;
}}

</style>

</head>

<body>

<header>
    <a href="/">
        <img src="/445285.png" alt="Marvie Kings">
    </a>

    <a href="/page/">← The Page</a>
</header>

<main>

    <p class="eyebrow">The Page</p>

    <h1>Blogs</h1>

    {''.join(c for _, c in cards) or '<p>No posts yet.</p>'}

</main>

</body>
</html>'''


os.makedirs("page/blog", exist_ok=True)

with open(
    "page/blog/index.html",
    "w",
    encoding="utf-8"
) as file:
    file.write(listing)


# Build the sitemap
sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n'
sitemap += '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'

for u in urls:
    sitemap += f"<url><loc>{SITE}{u}</loc></url>\n"

sitemap += "</urlset>\n"

with open("sitemap.xml", "w", encoding="utf-8") as file:
    file.write(sitemap)


print("Built", len(cards), "posts")
