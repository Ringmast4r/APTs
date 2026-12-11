"""What the other scripts in this folder share: where the files are, how the data file is read and written,
and how two spellings of a name are recognised as the same name.

The data file is data/groups.json. It is the list. apts.md and the pages in list/ are made from it by build_list.py.
"""
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "groups.json"
CATALOGS = ROOT / "data" / "catalogs.json"
STATS = ROOT / "data" / "stats.json"

# The countries that appear in the list. Flags for them are in docs/flags (from flag-icons).
COUNTRIES = {
    "AE": "United Arab Emirates", "AT": "Austria", "BR": "Brazil", "BY": "Belarus", "CN": "China", "DZ": "Algeria",
    "EG": "Egypt", "ES": "Spain", "FR": "France", "ID": "Indonesia", "IL": "Israel", "IN": "India", "IQ": "Iraq",
    "IR": "Iran", "IT": "Italy", "KE": "Kenya", "KH": "Cambodia", "KP": "North Korea", "KR": "South Korea",
    "KZ": "Kazakhstan", "LB": "Lebanon", "LY": "Libya", "MA": "Morocco", "MY": "Malaysia", "NG": "Nigeria",
    "PK": "Pakistan", "PS": "Palestine", "RO": "Romania", "RU": "Russia", "SG": "Singapore", "SY": "Syria",
    "TN": "Tunisia", "TR": "Turkey", "TW": "Taiwan", "UA": "Ukraine", "US": "United States", "VN": "Vietnam",
}
# Other ways the catalogs and the old list write those countries.
COUNTRY_WORDS = {
    "china": "CN", "russia": "RU", "russian federation": "RU", "iran": "IR", "iran (islamic republic of)": "IR",
    "north korea": "KP", "korea (democratic people's republic of)": "KP", "south korea": "KR", "korea (republic of)": "KR",
    "vietnam": "VN", "india": "IN", "pakistan": "PK", "turkey": "TR", "türkiye": "TR", "lebanon": "LB", "usa": "US",
    "united states": "US", "uae": "AE", "united arab emirates": "AE", "brazil": "BR", "nigeria": "NG", "palestine": "PS",
    "syria": "SY", "belarus": "BY", "israel": "IL", "austria": "AT", "singapore": "SG", "ukraine": "UA", "france": "FR",
}
NOT_STATED = "Not stated"


def norm(name):
    """A name as letters and digits only, lower case, accents removed: 'APT 28', 'APT-28' and 'apt28' are one name."""
    plain = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "", plain.lower())


def keys(name):
    """The spellings a name is looked up under. 'Equation Group' also answers to 'Equation', 'The Gentlemen' to 'Gentlemen'."""
    found = {norm(name)}
    short = re.sub(r"^the\s+", "", name.strip(), flags=re.I)
    short = re.sub(r"\s+(group|team|gang)$", "", short, flags=re.I)
    found.add(norm(short))
    return {k for k in found if len(k) >= 3 and k not in {"none", "unknown"}}


def names_of(group):
    return [group["name"]] + group["aliases"]


def load():
    return json.loads(DATA.read_text(encoding="utf-8"))


def save(groups):
    """One group after the other, one line for each thing said about it, so a change shows as one changed line."""
    groups.sort(key=lambda g: (norm(g["name"]), g["name"]))
    one = lambda g: " {\n" + ",\n".join(f"  {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}" for k, v in g.items()) + "\n }"
    DATA.write_text("[\n" + ",\n".join(one(g) for g in groups) + "\n]\n", encoding="utf-8", newline="\n")


class Index:
    """Every spelling of every name and alias, and the groups it leads to. A group's own name counts before an alias."""

    def __init__(self, groups):
        self.by_name, self.by_alias = {}, {}
        for g in groups:
            self.add(g)

    def add(self, g):
        for k in keys(g["name"]):
            self.by_name.setdefault(k, []).append(g)
        for a in g["aliases"]:
            for k in keys(a):
                if g not in self.by_alias.setdefault(k, []):
                    self.by_alias[k].append(g)

    def find(self, name):
        """Groups whose name is this, then groups that list it as an alias. No group twice."""
        out = []
        for table in (self.by_name, self.by_alias):
            for k in keys(name):
                for g in table.get(k, []):
                    if g not in out:
                        out.append(g)
        return out

    def knows(self, name):
        return any(k in self.by_name or k in self.by_alias for k in keys(name))


def letter(name):
    """The page a group is on: its first letter, or '0-9' for a digit or a sign."""
    first = unicodedata.normalize("NFKD", name.lstrip("[( ")).encode("ascii", "ignore").decode()[:1].upper()
    return first if "A" <= first <= "Z" else "0-9"


def sponsor(group):
    """Where a group is counted: under a country, as crime, or as not stated. One place for each group."""
    if group["kind"] == "crime":
        return "Crime"
    if group["kind"] in ("state", "country") and group["countries"]:      # "country": placed there, no government named
        return COUNTRIES[group["countries"][0]]
    if group["kind"] == "other":
        return "Other"
    return NOT_STATED
