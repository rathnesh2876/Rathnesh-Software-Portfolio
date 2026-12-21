"""Builds the four pages into site/ from content.py."""
import shutil
from html import escape as e
from pathlib import Path

import content as c

ROOT = Path(__file__).parent
OUT = ROOT / "site"
P = c.PROFILE
NAV = [("index", "Home"), ("about", "About"), ("projects", "Projects"), ("certificates", "Certificates")]


def resume_button():
    return f'<a class="button" href="files/{e(P["resume"])}" download>Download resume</a>'


def papers():
    """Project sheets floating behind every page (made from PROJECTS in content.py)."""
    shown = [p for p in c.PROJECTS if p["image"]]
    sheets = "".join(
        f'<figure class="sheet"><img src="images/{e(p["image"])}" alt="">'
        f'<figcaption>{e(p["title"])}<small>{e(p["tech"])}</small></figcaption></figure>'
        for p in shown * 2)
    return f'<div class="desk" aria-hidden="true">{sheets}</div>'


def layout(page, title, body):
    links = "".join(
        f'<a href="{key}.html"{" aria-current=page" if key == page else ""}>{label}</a>'
        for key, label in NAV)
    phone = f'<a href="tel:{P["phone"].replace(" ", "")}">{e(P["phone"])}</a>' if P["phone"] else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} | {e(P["name"])}</title>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700&family=Instrument+Sans:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
<link rel="stylesheet" href="papers.css">
</head>
<body>
{papers()}
<header>
  <a class="brand" href="index.html" aria-label="Home"><img src="images/{e(P["photo"])}" alt="">{e(P["name"])}</a>
  <nav>{links}</nav>
</header>
<main>{body}</main>
<footer>
  <a href="mailto:{e(P["email"])}">{e(P["email"])}</a>{phone}
  <a href="{e(P["linkedin"])}">LinkedIn</a><a href="{e(P["github"])}">GitHub</a>
</footer>
<script src="script.js"></script>
<script src="papers.js"></script>
</body>
</html>
"""


def cards(items):
    return "".join(f'<article class="card tilt"><h3>{e(t)}</h3><p>{e(x)}</p></article>' for t, x in items)


def home():
    ring = "".join(f'<li style="--i:{i}">{e(x)}</li>' for i, x in enumerate(c.STACK))
    stats = "".join(f'<div class="card tilt"><strong>{e(n)}</strong>{e(t)}</div>' for n, t in c.STATS)
    steps = "".join(f"<li><h3>{e(t)}</h3><p>{e(x)}</p></li>" for t, x in c.PROCESS)
    featured = "".join(
        f'<a class="card tilt work" href="projects.html"><img src="images/{e(p["image"])}" alt="">'
        f'<h3>{e(p["title"])}</h3><p>{e(p["text"])}</p></a>'
        for p in c.PROJECTS[:3])
    return f"""<section class="hero">
  <div>
    <h1>{e(P["name"])}</h1>
    <p class="role">{e(P["role"])}, {e(P["location"])}</p>
    <p>{e(P["intro"])}</p>
    <p class="actions">{resume_button()}<a class="button outline" href="projects.html">View projects</a></p>
  </div>
  <div class="stage tilt">
    <img class="portrait" src="images/{e(P["hero_photo"])}" alt="Portrait of {e(P["name"])}">
    <pre class="code">const developer = {{
  name: "Rathnesh",
  stack: ["Python", "JS"],
  ships: "clean code"
}};</pre>
  </div>
</section>
<div class="grid stats">{stats}</div>
<h2>What I do</h2><div class="grid">{cards(c.SERVICES)}</div>
<h2>My tech stack</h2><div class="orbit"><ul>{ring}</ul></div>
<h2>How I work</h2><ol class="grid steps">{steps}</ol>
<h2>Featured work</h2><div class="grid">{featured}</div>"""


def timeline(heading, items):
    rows = ""
    for title, place, date, points in items:
        bullets = "".join(f"<li>{e(x)}</li>" for x in points)
        rows += (f'<article class="row"><p class="date">{e(date)}</p><div><h3>{e(title)}</h3>'
                 f'<p>{e(place)}</p><ul>{bullets}</ul></div></article>')
    return f"<h2>{heading}</h2>{rows}"


def about():
    education = [(t, place, date, [score]) for t, place, date, score in c.EDUCATION]
    skills = "".join(f'<article class="row"><h3>{e(k)}</h3><p>{e(v)}</p></article>' for k, v in c.SKILLS.items())
    return (f'<h1>About me</h1><p class="lead">{e(c.ABOUT)}</p>{resume_button()}'
            + timeline("Internships", c.INTERNSHIPS) + timeline("Education", education)
            + timeline("Training", c.TRAINING) + f"<h2>Skills</h2>{skills}")


def projects():
    cards = ""
    for p in c.PROJECTS:
        image = f'<img src="images/{e(p["image"])}" alt="{e(p["title"])} preview" loading="lazy">' if p["image"] else ""
        link = f'<a href="{e(p["link"])}">View project</a>' if p["link"] else ""
        cards += (f'<article class="project card tilt">{image}<div><h2>{e(p["title"])}</h2>'
                  f'<p class="date">{e(p["tech"])}</p><p>{e(p["text"])}</p>'
                  f'<ul>{"".join(f"<li>{e(x)}</li>" for x in c.POINTS.get(p["title"], []))}</ul>{link}</div></article>')
    return f"<h1>Projects</h1>{cards}"


def certificates():
    cards = "".join(
        f'<article class="card tilt"><a href="files/{f}.pdf"><img src="images/{f}.jpg" alt="{e(t)} certificate" loading="lazy"></a>'
        f'<h3>{e(t)}</h3><p>{e(by)}</p><a href="files/{f}.pdf" download>Download PDF</a></article>'
        for t, by, f in c.CERTIFICATES)
    return f'<h1>Certificates</h1><div class="grid">{cards}</div>'


def build():
    OUT.mkdir(exist_ok=True)
    for folder in ("images", "files"):
        shutil.copytree(ROOT / folder, OUT / folder, dirs_exist_ok=True)
    for name in ("style.css", "papers.css", "script.js", "papers.js"):
        shutil.copy(ROOT / name, OUT)
    for (key, title), render in zip(NAV, (home, about, projects, certificates)):
        (OUT / f"{key}.html").write_text(layout(key, title, render()), encoding="utf-8")
    print("Done. Open site/index.html")


if __name__ == "__main__":
    build()
