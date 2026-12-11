"""Holds the list against three public catalogs of threat groups, and adds what the list does not have.

  python tools/catalogs.py check     reads the catalogs again and says which of their names the list does not know.
                                     Ends with status 0 only when there are none
  python tools/catalogs.py add       adds every group the list does not know, and the catalogs' other names for the
                                     groups it does know, to data/groups.json. Then run build_list.py

  --cache DIR   keep the downloaded catalogs in DIR and use what is already there (the largest is 55 MB)

The catalogs:
  MITRE ATT&CK       the groups of the Enterprise, Mobile and ICS collections (attack-stix-data)
  MISP galaxy        the threat-actor cluster of the MISP project
  Microsoft          the names Microsoft gives threat actors, with the names others use (MicrosoftMapping.json)

What "the same group" means here. A catalog entry belongs to a group in the list when one of them carries the other's
name: the list knows the entry's name, or the entry lists the group's name among its other names. Then the catalog's
other names are added to that group, each marked with the catalog it came from. Two entries that only share some third
name stay two groups (APT4 and APT18 share one, and are not the same group). An entry that belongs to no group becomes a
group of its own, in the catalog's words. Nothing the list already says about a group is changed.

Only the standard library is used.
"""
import argparse
import datetime
import hashlib
import json
import re
import sys
import tempfile
import urllib.request
from pathlib import Path

import aptlib
from aptlib import COUNTRIES, COUNTRY_WORDS, NOT_STATED, Index, keys, norm

FILES = {
    "enterprise-attack.json": "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json",
    "mobile-attack.json": "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/mobile-attack/mobile-attack.json",
    "ics-attack.json": "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/ics-attack/ics-attack.json",
    "misp-threat-actor.json": "https://raw.githubusercontent.com/MISP/misp-galaxy/main/clusters/threat-actor.json",
    "microsoft-mapping.json": "https://raw.githubusercontent.com/microsoft/mstic/master/PublicFeeds/ThreatActorNaming/MicrosoftMapping.json",
}
TITLES = {"mitre": "MITRE ATT&CK", "misp": "MISP galaxy", "microsoft": "Microsoft"}
ABOUT_LIMIT = 240
NO_BREAK = re.compile(r"(?:\b(?:U\.S|U\.K|e\.g|i\.e|a\.k\.a|aka|Inc|Ltd|Corp|Co|Dr|Mr|Ms|vs|etc|No|St|Gen|Lt|Col|approx)|\b[A-Z])\.$")


def fetch(cache):
    cache.mkdir(parents=True, exist_ok=True)
    for name, url in FILES.items():
        file = cache / name
        if not file.exists():
            print("reading", url, flush=True)
            req = urllib.request.Request(url, headers={"User-Agent": "apts-catalog-check"})
            with urllib.request.urlopen(req, timeout=300) as r:
                file.write_bytes(r.read())
    return cache


def tidy(text):
    """A catalog's description as plain words: no citations, no links, no line breaks."""
    text = re.sub(r"\(Citation:[^)]*\)", "", text or "")
    text = re.sub(r"\[([^\]]+)\]\((?:https?://)[^)]*\)", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    return re.sub(r"\s+", " ", text).replace(" .", ".").strip()


def about(text):
    """The first sentence or two of a description, at most ABOUT_LIMIT letters. A longer first sentence is cut at a word."""
    text = tidy(text)
    if not text:
        return None
    sentences, start = [], 0
    for m in re.finditer(r"[.!?][\"”')\]]?\s+(?=[A-Z\[“\"(])", text):
        piece = text[start:m.end()].strip()
        if NO_BREAK.search(piece):
            continue
        sentences.append(piece)
        start = m.end()
    sentences.append(text[start:].strip())
    out = ""
    for s in sentences:
        if len(out) + len(s) + 1 > ABOUT_LIMIT:
            break
        out = (out + " " + s).strip()
    if not out:
        cut = sentences[0][:ABOUT_LIMIT]
        out = cut[:cut.rfind(" ")].rstrip(",;:(") + " …"
    return out


def since(text):
    m = re.search(r"\b(?:active|operating|operational|in operation)\s+since\s+(?:at least\s+)?(?:(?:early|mid|late|the|around|approximately|about|"
                  r"January|February|March|April|May|June|July|August|September|October|November|December)[\s-]+)*((?:19|20)\d\d)\b", tidy(text), re.I)
    return m.group(1) if m else None


def mitre(cache):
    """Groups that are neither revoked nor deprecated, once each, from the three collections."""
    seen, version = {}, None
    for name in ("enterprise-attack.json", "mobile-attack.json", "ics-attack.json"):
        bundle = json.loads((cache / name).read_text(encoding="utf-8"))
        for o in bundle["objects"]:
            if o["type"] == "x-mitre-collection" and name.startswith("enterprise"):
                version = o.get("x_mitre_version")
            if o["type"] != "intrusion-set" or o.get("revoked") or o.get("x_mitre_deprecated"):
                continue
            gid = next(r["external_id"] for r in o["external_references"] if r.get("source_name") == "mitre-attack")
            if gid in seen:
                continue
            seen[gid] = {
                "catalog": "mitre", "id": gid, "name": o["name"],
                "aliases": [a for a in o.get("aliases", []) if a != o["name"]],
                "about": about(o.get("description", "")), "since": since(o.get("description", "")),
                "countries": [], "attribution": None, "kind": "unstated", "targets": None, "refs": [f"https://attack.mitre.org/groups/{gid}/"],
            }
    return version, sorted(seen.values(), key=lambda e: e["id"])


def misp(cache):
    galaxy = json.loads((cache / "misp-threat-actor.json").read_text(encoding="utf-8"))
    out = []
    for v in galaxy["values"]:
        meta = v.get("meta", {})
        code = (meta.get("country") or "").strip().upper()
        state = meta.get("cfr-suspected-state-sponsor")
        state = state[0] if isinstance(state, list) and state else state
        state_code = COUNTRY_WORDS.get((state or "").lower())
        if code not in COUNTRIES:
            code = state_code or ""
        motive = meta.get("motive")
        crime = isinstance(motive, str) and motive.strip().lower() == "cybercrime"
        if code and state_code == code:
            attribution, kind = f"{COUNTRIES[code]} (suspected state sponsor)", "state"
        elif code:
            attribution, kind = COUNTRIES[code], "crime" if crime else "country"
        else:
            attribution, kind = NOT_STATED, "crime" if crime else "unstated"
        sectors = []
        for key in ("cfr-target-category", "targeted-sector"):
            for s in meta.get(key) or []:
                if s.lower() not in [x.lower() for x in sectors]:
                    sectors.append(s)
        victims = []
        for s in meta.get("cfr-suspected-victims") or []:
            if s not in victims:
                victims.append(s)
        targets = ", ".join(sectors)
        if victims:
            more = f" and {len(victims) - 8} more" if len(victims) > 8 else ""
            targets = (targets + ". " if targets else "") + "Named victims: " + ", ".join(victims[:8]) + more
        year = meta.get("since") if isinstance(meta.get("since"), str) and re.fullmatch(r"(19|20)\d\d", meta.get("since", "")) else None
        out.append({
            "catalog": "misp", "id": v["uuid"], "name": v["value"].strip(),
            "aliases": [s.strip() for s in meta.get("synonyms") or [] if s.strip() and s.strip() != v["value"].strip()],
            "about": about(v.get("description", "")), "since": year or since(v.get("description", "")),
            "countries": [code] if code else [], "attribution": attribution, "kind": kind,
            "targets": targets or None, "refs": (meta.get("refs") or [])[:3],
        })
    return str(galaxy["version"]), out


def microsoft(cache):
    raw = (cache / "microsoft-mapping.json").read_bytes()
    out = []
    for r in json.loads(raw.decode("utf-8-sig")):
        origin = (r.get("Origin/Threat") or "").strip()
        code = COUNTRY_WORDS.get(origin.split(",")[0].strip().lower())
        if "financially motivated" in origin.lower():
            kind = "crime"
        elif code:
            kind = "country"
        else:
            kind = "other" if origin else "unstated"
        if code:
            origin = ", ".join([COUNTRIES[code]] + [p.strip() for p in origin.split(",")[1:]])
        name = r["Threat actor name"].strip()
        out.append({
            "catalog": "microsoft", "id": name, "name": name,
            "aliases": [a.strip() for a in (r.get("Other names") or "").split(",") if a.strip()],
            "about": None, "since": None, "countries": [code] if code else [], "attribution": origin or NOT_STATED, "kind": kind,
            "targets": None, "refs": ["https://learn.microsoft.com/en-us/defender-xdr/microsoft-threat-actor-naming"],
        })
    return hashlib.sha256(raw).hexdigest()[:12], out


def read_all(cache):
    return {"mitre": mitre(cache), "misp": misp(cache), "microsoft": microsoft(cache)}


def missing(groups, entries):
    index = Index(groups)
    lost = []
    for e in entries:
        gone = [n for n in [e["name"]] + e["aliases"] if keys(n) and not index.knows(n)]
        if gone:
            lost.append((e, gone))
    return lost


def check(groups, catalogs):
    bad = 0
    for cat, (version, entries) in catalogs.items():
        names = sum(1 + len(e["aliases"]) for e in entries)
        lost = missing(groups, entries)
        gone = sum(len(g) for _, g in lost)
        label = f"{TITLES[cat]} ({'version ' + version if cat != 'microsoft' else 'file ' + version})"
        if not lost:
            print(f"ok       {label}: {len(entries)} groups, {names} names, all in the list")
        else:
            bad += len(lost)
            print(f"MISSING  {label}: {gone} of {names} names are not in the list, in {len(lost)} of {len(entries)} groups")
            for e, g in lost[:40]:
                print(f"           {e['name']}: {', '.join(g[:6])}{' ...' if len(g) > 6 else ''}")
            if len(lost) > 40:
                print(f"           and {len(lost) - 40} more groups")
    return bad


def best(index, entry, before):
    """The group in the list a catalog entry belongs to, or None. Only groups that were there before this catalog count."""
    ok = lambda g: id(g) in before
    for k in keys(entry["name"]):                                  # the list has a group of this name
        for g in index.by_name.get(k, []):
            if ok(g):
                return g, "same name"
    for k in keys(entry["name"]):                                  # the list has this name as someone's other name
        for g in index.by_alias.get(k, []):
            if ok(g):
                return g, "the catalog's name is one of its other names"
    hits = {}
    for a in entry["aliases"]:                                     # the catalog lists a group's own name among its other names
        for k in keys(a):
            for g in index.by_name.get(k, []):
                if ok(g):
                    hits.setdefault(id(g), [g, 0])[1] += 1
    if not hits:
        return None, None                                          # two entries that only share some third name stay two groups
    ranked = sorted(hits.values(), key=lambda h: (-h[1], norm(h[0]["name"])))
    how = "the catalog lists its name"
    if len(ranked) > 1:
        how += " (it also lists: " + ", ".join(h[0]["name"] for h in ranked[1:4]) + ")"
    return ranked[0][0], how


def add(groups, catalogs, today, report):
    index = Index(groups)
    counts = {}
    for cat, (_, entries) in catalogs.items():
        before = {id(g) for g in groups}
        new = joined = names = 0
        for e in entries:
            g, how = best(index, e, before)
            if g is None:
                g = {"name": e["name"], "attribution": e["attribution"] or NOT_STATED, "countries": e["countries"], "kind": e["kind"],
                     "aliases": [], "alias_sources": {}}
                if e["since"]:
                    g["active"] = f"Since {e['since']}"
                if e["targets"]:
                    g["targets"] = e["targets"]
                if e["about"]:
                    g["about"], g["about_from"] = e["about"], cat
                g["added"], g["sources"], g["refs"] = today, {}, e["refs"]
                groups.append(g)
                new += 1
                report.append(f"NEW    {cat:9} {e['name']}")
            else:
                joined += 1
                if "same name" not in how:
                    report.append(f"JOIN   {cat:9} {e['name']}  ->  {g['name']}  [{how}]")
                if g["attribution"] == NOT_STATED and e["attribution"] not in (None, NOT_STATED) and "added" in g and g["added"] == today:
                    g["attribution"], g["countries"], g["kind"] = e["attribution"], e["countries"], e["kind"]
                if e["targets"] and "targets" not in g:
                    g["targets"] = e["targets"]
                if e["since"] and "active" not in g:
                    g["active"] = f"Since {e['since']}"
                if e["about"] and "about" not in g and g.get("added") == today:
                    g["about"], g["about_from"] = e["about"], cat
            g["sources"].setdefault(cat, [])
            if e["id"] not in g["sources"][cat]:
                g["sources"][cat].append(e["id"])
            mine = {k for n in aptlib.names_of(g) for k in keys(n)}
            for a in ([e["name"]] if norm(e["name"]) != norm(g["name"]) else []) + e["aliases"]:
                if keys(a) and not (keys(a) & mine) and norm(a) not in {norm(x) for x in g["aliases"]}:
                    g["aliases"].append(a)
                    g["alias_sources"][a] = [cat]
                    mine |= keys(a)
                    names += 1
                else:
                    for have in g["aliases"]:
                        if norm(have) == norm(a) and cat not in g["alias_sources"].setdefault(have, ["list"]):
                            g["alias_sources"][have].append(cat)
            index = Index(groups) if g["aliases"] or new else index
        counts[cat] = {"new_groups": new, "joined": joined, "names_added": names}
        print(f"{TITLES[cat]}: {new} new groups, {joined} entries joined to groups already in the list, {names} other names added")
    return counts


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", choices=["check", "add"])
    ap.add_argument("--cache", type=Path, default=Path(tempfile.gettempdir()) / "apts-catalogs")
    ap.add_argument("--report", type=Path, help="with add: write what was joined to what, line by line, to this file")
    a = ap.parse_args()
    catalogs = read_all(fetch(a.cache))
    groups = aptlib.load()
    today = datetime.date.today().isoformat()
    if a.what == "add":
        report = []
        counts = add(groups, catalogs, today, report)
        aptlib.save(groups)
        if a.report:
            a.report.write_text("\n".join(report) + "\n", encoding="utf-8")
    bad = check(groups, catalogs)
    if a.what == "add" or not bad:
        seen = json.loads(aptlib.CATALOGS.read_text(encoding="utf-8")) if aptlib.CATALOGS.exists() else {}
        for cat, (version, entries) in catalogs.items():
            seen.setdefault(cat, {}).update({"title": TITLES[cat], "version": version, "groups": len(entries),
                                             "names": sum(1 + len(e["aliases"]) for e in entries), "checked": today})
            if a.what == "add":
                seen[cat].update(counts[cat])
        aptlib.CATALOGS.write_text(json.dumps(seen, indent=1) + "\n", encoding="utf-8", newline="\n")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
