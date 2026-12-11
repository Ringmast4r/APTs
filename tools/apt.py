"""Looks a threat group up by any of its names.

  python tools/apt.py "Fancy Bear"        the group that carries this name, with everything the list says about it
  python tools/apt.py fancy               names that only contain the word are offered when nothing matches exactly
  python tools/apt.py --country Iran      every group placed in a country
  python tools/apt.py --count             the size of the list

Spelling is forgiving: "APT 28", "apt-28" and "APT28" are the same name. Only the standard library is used.
"""
import argparse
import sys
import textwrap

import aptlib
from aptlib import COUNTRIES, Index, norm

WIDE = 96


def show(g, asked=None):
    line = lambda label, text: print(textwrap.fill(text, WIDE, initial_indent=f"  {label:<13}", subsequent_indent=" " * 15))
    head = g["name"]
    if asked and norm(asked) != norm(g["name"]):
        head += f'   (also called "{next((a for a in g["aliases"] if norm(a) == norm(asked)), asked)}")'
    print(head)
    line("Attribution", g["attribution"])
    if g["aliases"]:
        line("Aliases", ", ".join(g["aliases"]))
    for key, label in (("active", "Active"), ("targets", "Targets"), ("notable", "Notable"), ("see", "See"), ("about", "About")):
        if g.get(key):
            line(label, g[key])
    where = [f"MITRE ATT&CK {i}" for i in g["sources"].get("mitre", [])]
    where += ["MISP galaxy"] if g["sources"].get("misp") else []
    where += [f"Microsoft ({', '.join(g['sources']['microsoft'])})"] if g["sources"].get("microsoft") else []
    if where:
        line("Catalogs", " · ".join(where))
    print()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("name", nargs="*")
    ap.add_argument("--country")
    ap.add_argument("--count", action="store_true")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    groups = aptlib.load()
    if a.count:
        print(f"{len(groups):,} groups under {sum(1 + len(g['aliases']) for g in groups):,} names")
        return 0
    if a.country:
        code = aptlib.COUNTRY_WORDS.get(a.country.lower()) or next((c for c, n in COUNTRIES.items() if n.lower() == a.country.lower()), None)
        if not code:
            print(f'no country called "{a.country}" in the list. The list knows: ' + ", ".join(sorted(COUNTRIES.values())))
            return 1
        mine = [g for g in groups if code in g["countries"]]
        print(f"{len(mine)} groups placed in {COUNTRIES[code]}:")
        print(textwrap.fill(", ".join(g["name"] for g in mine), WIDE, initial_indent="  ", subsequent_indent="  "))
        return 0
    asked = " ".join(a.name).strip()
    if not asked:
        ap.print_help()
        return 1
    found = Index(groups).find(asked)
    if found:
        for g in found:
            show(g, asked)
        return 0
    near = [(g, n) for g in groups for n in aptlib.names_of(g) if norm(asked) and norm(asked) in norm(n)]
    if not near:
        print(f'"{asked}" is not in the list: not as a name and not inside one.')
        return 1
    print(f'No group is called exactly "{asked}". Names that contain it:')
    for g, n in near[:30]:
        print(f"  {n}" + ("" if n == g["name"] else f"  ->  {g['name']}"))
    if len(near) > 30:
        print(f"  and {len(near) - 30} more")
    return 0


if __name__ == "__main__":
    sys.exit(main())
