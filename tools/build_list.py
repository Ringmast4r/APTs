"""Makes the pages people read from data/groups.json: apts.md (every group on one page, A to Z, with every other name)
and one page for each letter in list/ (what is known about each group).

  python tools/build_list.py

It also writes data/stats.json, the numbers the README and its pictures quote. Only the standard library is used.
"""
import datetime
import html
import json
import re
from collections import Counter

import aptlib
from aptlib import COUNTRIES, NOT_STATED, ROOT, letter, norm, sponsor

CATALOG_PAGES = {
    "mitre": "https://attack.mitre.org/groups/",
    "misp": "https://github.com/MISP/misp-galaxy/blob/main/clusters/threat-actor.json",
    "microsoft": "https://learn.microsoft.com/en-us/defender-xdr/microsoft-threat-actor-naming",
}
MITRE_NOTICE = "© 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation."


def md(text):
    """Words as GitHub shows them: nothing in a name may start a link, a table cell or a tag."""
    return re.sub(r"([\\|*\[\]`_~])", r"\\\1", html.escape(text, quote=False))


def flag(code, up=""):
    return f'<img src="{up}docs/flags/{code.lower()}.svg" width="20" height="15" alt="Flag of {COUNTRIES[code]}">'


def long_date(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{d.strftime('%B')} {d.day}, {d.year}"


def anchors(groups):
    """A fixed place for each group on its page, from its name. Two names that come out the same get a number."""
    seen, out = Counter(), {}
    for g in groups:
        slug = re.sub(r"[^a-z0-9]+", "-", norm(g["name"]) and re.sub(r"[^A-Za-z0-9]+", "-", g["name"]).lower()).strip("-") or "group"
        seen[(letter(g["name"]), slug)] += 1
        n = seen[(letter(g["name"]), slug)]
        out[id(g)] = slug if n == 1 else f"{slug}-{n}"
    return out


def page_of(g):
    return f"list/{letter(g['name']).lower()}.md"


def short_attribution(g, up=""):
    if g["countries"]:
        text = " ".join(f"{flag(c, up)} {COUNTRIES[c]}" for c in g["countries"])
        return text + (" · crime" if g["kind"] == "crime" else "")
    return md(g["attribution"])


def catalogs_line(g):
    parts = []
    for gid in g["sources"].get("mitre", []):
        parts.append(f'<a href="{CATALOG_PAGES["mitre"]}{gid}/">MITRE ATT&amp;CK {gid}</a>')
    if g["sources"].get("misp"):
        parts.append("MISP galaxy")
    if g["sources"].get("microsoft"):
        parts.append("Microsoft")
    return " · ".join(parts)


def card(g, anchor):
    flags = " ".join(flag(c, "../") for c in g["countries"])
    lines = [f'### <a id="{anchor}"></a>{md(g["name"])}', ""]
    lines.append(f"- **Attribution**: {(flags + ' ') if flags else ''}{md(g['attribution'])}")
    if g["aliases"]:
        lines.append(f"- **Aliases**: {', '.join(md(a) for a in g['aliases'])}")
    for key, label in (("active", "Active"), ("targets", "Targets"), ("notable", "Notable"), ("see", "See")):
        if g.get(key):
            lines.append(f"- **{label}**: {md(g[key])}")
    if g.get("about"):
        where = {"mitre": "MITRE ATT&amp;CK", "misp": "MISP galaxy"}[g["about_from"]]
        lines.append(f"- **About**: {md(g['about'])} <sub>({where})</sub>")
    if catalogs_line(g):
        lines.append(f"- **Catalogs**: {catalogs_line(g)}")
    return "\n".join(lines) + "\n"


def main():
    groups = aptlib.load()
    catalogs = json.loads(aptlib.CATALOGS.read_text(encoding="utf-8"))
    checked = max(c["checked"] for c in catalogs.values())
    where = anchors(groups)
    letters = sorted({letter(g["name"]) for g in groups}, key=lambda x: (x != "0-9", x))
    names = sum(1 + len(g["aliases"]) for g in groups)
    by_sponsor = Counter(sponsor(g) for g in groups)
    countries = sorted(((n, c) for n, c in by_sponsor.items() if n not in ("Crime", "Other", NOT_STATED)), key=lambda x: (-x[1], x[0]))
    code_of = {v: k for k, v in COUNTRIES.items()}
    first = sum(1 for g in groups if g["added"] == "2025-11-10")

    stats = {
        "groups": len(groups), "names": names, "checked": checked, "checked_long": long_date(checked),
        "first_list": first, "added": len(groups) - first,
        "countries": [{"name": n, "code": code_of[n], "groups": c} for n, c in countries],
        "crime": by_sponsor["Crime"], "other": by_sponsor["Other"], "not_stated": by_sponsor[NOT_STATED],
        "with_country": sum(c for _, c in countries), "letters": len(letters),
        "in_catalog": {k: sum(1 for g in groups if g["sources"].get(k)) for k in ("mitre", "misp", "microsoft")},
        "in_no_catalog": sum(1 for g in groups if not g["sources"]),
        "catalogs": catalogs,
    }
    aptlib.STATS.write_text(json.dumps(stats, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

    jump = " · ".join(f"[{x}](#{x.lower()})" for x in letters)
    top = [
        "# APT // Master List",
        "",
        '<p align="center"><img src="APT.png" width="100%" alt="Twelve hooded figures, each over the name of a threat group: Sandworm, APT29, APT28, Lazarus Group, APT41, Mustang Panda, Charming Kitten, OilRig, Turla, APT31, APT33 and APT10"></p>',
        "",
        f"**{len(groups):,} threat groups under {names:,} names.** Every group is here once, from A to Z, with every other name it is known by. "
        f"Its name leads to what is known about it. To find a group by any of its names, search this page (Ctrl+F), or ask "
        f"[`tools/apt.py`](tools/apt.py).",
        "",
        f"The list was held against three public catalogs on {long_date(checked)}: "
        f"[MITRE ATT&CK](https://attack.mitre.org/groups/) {catalogs['mitre']['version']} ({catalogs['mitre']['groups']} groups), the "
        f"[MISP galaxy]({CATALOG_PAGES['misp']}) of threat actors, version {catalogs['misp']['version']} ({catalogs['misp']['groups']:,} groups), and "
        f"[the names Microsoft gives threat actors]({CATALOG_PAGES['microsoft']}) ({catalogs['microsoft']['groups']} groups). "
        f"Every name in all three is in this list. [How the list is kept, and what its words mean](docs/sources.md).",
        "",
        "## Where the groups are placed",
        "",
        "The country a group is placed in by this list or by a catalog. Criminal groups are counted as crime, wherever they are. "
        "A country here is where a group is said to work from. Whether a government stands behind it is said on the group's own entry, where it is known.",
        "",
        "| | Groups |",
        "|:--|--:|",
    ]
    for n, c in countries:
        top.append(f"| {flag(code_of[n])} {n} | {c:,} |")
    top += [f"| Crime | {by_sponsor['Crime']:,} |", f"| A region, a company for hire, or a group Microsoft is still naming | {by_sponsor['Other']:,} |",
            f"| Not stated | {by_sponsor[NOT_STATED]:,} |", f"| **All** | **{len(groups):,}** |", "", "## A to Z", "", jump, ""]
    for x in letters:
        mine = [g for g in groups if letter(g["name"]) == x]
        top += [f"## {x}", "", f"{len(mine):,} groups. [All of them, with what is known about each](list/{x.lower()}.md).", "",
                "| Group | Placed in | Also called |", "|:--|:--|:--|"]
        for g in mine:
            top.append(f"| [{md(g['name'])}]({page_of(g)}#{where[id(g)]}) | {short_attribution(g)} | {', '.join(md(a) for a in g['aliases'])} |")
        top.append("")
    top += ["---", "", "Who is behind a group is seldom certain and often disputed, and two names from two companies seldom cover exactly the same people. "
            "Read every line here as \"reported as\", and follow the catalog links for the reports themselves.", "",
            f"Parts of this list come from MITRE ATT&CK®. {MITRE_NOTICE} Other parts come from the MISP galaxy (CC0 1.0) and from Microsoft's "
            "threat actor names (CC BY 4.0). [The full notes](docs/sources.md).", ""]
    (ROOT / "apts.md").write_text("\n".join(top), encoding="utf-8", newline="\n")

    out = ROOT / "list"
    out.mkdir(exist_ok=True)
    for old in out.glob("*.md"):
        old.unlink()
    nav = " · ".join(f"[{x}]({x.lower()}.md)" for x in letters)
    for x in letters:
        mine = [g for g in groups if letter(g["name"]) == x]
        page = [f"# APT // Master List: {x}", "", f"[The whole list on one page](../apts.md) · {nav}", "",
                f"{len(mine):,} groups. **Attribution**, **Active**, **Targets** and **Notable** are this list's own words where the group was in it "
                f"before {long_date(checked)}, and the catalogs' facts for the groups added then. **About** is a catalog's own sentence. "
                "[What the words mean](../docs/sources.md).", "", "---", ""]
        for g in mine:
            page += [card(g, where[id(g)]), "---", ""]
        page += [f"Parts of this page come from MITRE ATT&CK®. {MITRE_NOTICE} [The full notes](../docs/sources.md).", ""]
        (out / f"{x.lower()}.md").write_text("\n".join(page), encoding="utf-8", newline="\n")

    sizes = sorted(((f.stat().st_size, f.name) for f in out.glob("*.md")), reverse=True)
    print(f"{len(groups):,} groups, {names:,} names, {len(letters)} pages in list/")
    print(f"apts.md: {(ROOT / 'apts.md').stat().st_size // 1024} KB; largest page: {sizes[0][1]} {sizes[0][0] // 1024} KB")
    print("placed in:", ", ".join(f"{n} {c}" for n, c in countries[:8]), "...", f"crime {by_sponsor['Crime']}, other {by_sponsor['Other']}, not stated {by_sponsor[NOT_STATED]}")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    stale = [f"{n:,}" for n in (len(groups), names) if f"{n:,}" not in readme]
    if stale:
        print("README.md does not say", " or ".join(stale), "anywhere: its numbers are from an older list. So are its pictures (tools/readme).")


if __name__ == "__main__":
    main()
