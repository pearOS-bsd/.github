#!/usr/bin/env python3
"""Writes profile/stats/numbers.svg and languages.svg for the organisation README.

Numbers: public repositories and stars of the three organisations of the project
(pearOS-bsd, Pear-Project, pearOS-archlinux). Languages: the code of all public
repositories of pearOS-bsd, forks included, except the WebKit fork.
Needs `gh` (GITHUB_TOKEN in CI)."""
import json, subprocess, collections, html

ORGS = ["pearOS-bsd", "Pear-Project", "pearOS-archlinux"]
BSD = "pearOS-bsd"
SKIP_LANG_REPOS = {"WebKit"}      # the fork of WebKit: upstream code, mostly layout tests (JavaScript and HTML), would hide the project
FONT = "font-family='Segoe UI,Ubuntu,Sans-Serif'"
COLORS = {"C": "#a8b9cc", "Objective-C": "#438eff", "C++": "#f34b7d", "Python": "#3572A5", "Shell": "#89e051",
          "Swift": "#F05138", "Rust": "#dea584", "Makefile": "#427819", "Assembly": "#6E4C13", "Objective-C++": "#6866fb",
          "JavaScript": "#f1e05a", "HTML": "#e34c26", "CSS": "#563d7c", "Go": "#00ADD8", "Metal": "#8f14e9"}


def gh(path):
    out = subprocess.check_output(["gh", "api", "--paginate", path]).decode()
    return json.loads(out.replace("][", ","))


def card(title, body, h):
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='440' height='{h}' viewBox='0 0 440 {h}'>"
            f"<rect width='440' height='{h}' rx='6' fill='#1a1b27'/>"
            f"<text x='24' y='32' {FONT} font-size='18' font-weight='600' fill='#30d158'>{html.escape(title)}</text>{body}</svg>")


def main():
    stars = repos = 0
    per = []
    for o in ORGS:
        rs = gh(f"orgs/{o}/repos?per_page=100&type=public")
        s = sum(r["stargazers_count"] for r in rs)
        per.append((o, len(rs), s)); stars += s; repos += len(rs)
    rows = ""
    y = 62
    for label, val in [("Stars, all three organisations", stars), ("Public repositories", repos)]:
        rows += f"<text x='24' y='{y}' {FONT} font-size='14' fill='#70a5fd'>{label}</text><text x='416' y='{y}' text-anchor='end' {FONT} font-size='14' font-weight='600' fill='#38bdae'>{val}</text>"
        y += 26
    for o, n, s in per:
        rows += f"<text x='24' y='{y}' {FONT} font-size='12' fill='#a9b1d6'>{html.escape(o)}</text><text x='416' y='{y}' text-anchor='end' {FONT} font-size='12' fill='#a9b1d6'>{n} repos, {s} stars</text>"
        y += 22
    open("profile/stats/numbers.svg", "w").write(card("pearOS in numbers", rows, y + 8))

    langs = collections.Counter()
    for r in gh(f"orgs/{BSD}/repos?per_page=100&type=public"):
        if r["name"] in SKIP_LANG_REPOS:
            continue
        for k, v in json.loads(subprocess.check_output(["gh", "api", f"repos/{BSD}/{r['name']}/languages"]).decode()).items():
            langs[k] += v
    total = sum(langs.values()) or 1
    top = langs.most_common(8)
    bar = ""; x = 24
    for k, v in top:
        w = 392 * v / total
        bar += f"<rect x='{x:.1f}' y='50' width='{w:.1f}' height='8' fill='{COLORS.get(k, '#8b949e')}'/>"; x += w
    rows = f"<clipPath id='c'><rect x='24' y='50' width='392' height='8' rx='4'/></clipPath><g clip-path='url(#c)'>{bar}</g>"
    for i, (k, v) in enumerate(top):
        cx = 24 + (i % 2) * 200; cy = 84 + (i // 2) * 24
        rows += (f"<circle cx='{cx + 5}' cy='{cy - 4}' r='5' fill='{COLORS.get(k, '#8b949e')}'/>"
                 f"<text x='{cx + 16}' y='{cy}' {FONT} font-size='12' fill='#a9b1d6'>{html.escape(k)} {100 * v / total:.1f}%</text>")
    h = 84 + 24 * ((len(top) + 1) // 2)
    rows += f"<text x='24' y='{h + 6}' {FONT} font-size='10' fill='#6b7089'>All public repos incl. forks; the WebKit fork (mostly tests) is not counted.</text>"
    open("profile/stats/languages.svg", "w").write(card("Languages of the pearOS BSD project", rows, h + 18))
    print(stars, repos, top)


main()
