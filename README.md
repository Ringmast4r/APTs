<p align="center">
  <img src="docs/media/hero.webp" width="100%" alt="APT // Master List: the Ringmast4r top hat turns inside a globe of 1,167 lights, one for each threat group in the list, in bands of colour by the country each group is placed in, while a ring of light reads the globe from top to bottom">
</p>

<p align="center"><b>RINGMAST4R</b>&nbsp;&nbsp;·&nbsp;&nbsp;1,167 THREAT GROUPS&nbsp;&nbsp;·&nbsp;&nbsp;2,849 NAMES&nbsp;&nbsp;·&nbsp;&nbsp;HELD AGAINST 3 CATALOGS ON DECEMBER 11, 2026</p>

<p align="center">
<a href="./VERSION"><img src="https://img.shields.io/badge/Version-2.0.0-731B52?style=for-the-badge&labelColor=000000" alt="Version 2.0.0"></a>
<a href="apts.md"><img src="https://img.shields.io/badge/Groups-1%2C167-731B52?style=for-the-badge&labelColor=000000" alt="1,167 groups"></a>
<a href="apts.md"><img src="https://img.shields.io/badge/Names-2%2C849-000000?style=for-the-badge&labelColor=000000" alt="2,849 names"></a>
<a href="#-held_against_the_catalogs"><img src="https://img.shields.io/badge/Catalogs-3_read%2C_0_names_missing-731B52?style=for-the-badge&labelColor=000000" alt="Three catalogs read, no name missing"></a>
<a href="data/groups.json"><img src="https://img.shields.io/badge/Data-one_JSON_file-000000?style=for-the-badge&labelColor=000000" alt="The data is one JSON file"></a>
<a href="#-tech_stack---full"><img src="https://img.shields.io/badge/Tools-Python%2C_standard_library-000000?style=for-the-badge&labelColor=000000" alt="The tools are Python and use only the standard library"></a>
</p>

<br>

## `> what_is_this`

```text
you@lab:~$ cat apts.txt

  NAME:      APT // Master List
  LISTS:     1,167 threat groups, from A to Z, under the 2,849 names they go by
  SAYS:      where each is placed, since when, what it goes after, and where to read more
  ANSWERS:   "who is Forest Blizzard?" for any name, in any spelling
  CHECKED:   against MITRE ATT&CK 20.1, the MISP galaxy 361 and Microsoft's names
  STATUS:    [ 2.0.0 ] read and checked on December 11, 2026
```

An advanced persistent threat, APT for short, is a group that breaks into networks and stays: for a government, for money, or for a cause. Every company that tracks such groups gives them names of its own, so one group ends up with many. APT28 has 34 other names in this list: Fancy Bear, Sofacy, Forest Blizzard and 31 more.

This list puts every group on one page with every name it goes by, and gives each group an entry of its own. It began as 185 groups written by hand. On December 11, 2026 it was held against three public catalogs, and everything they had that the list did not was added: 982 groups and 1,390 other names. It is a quick reference for threat intelligence, adversary emulation, red team work and security research.

`Python` [`MITRE ATT&CK`](https://attack.mitre.org/groups/) [`MISP galaxy`](https://www.misp-galaxy.org/threat-actor/) [`Microsoft threat actor names`](https://learn.microsoft.com/en-us/defender-xdr/microsoft-threat-actor-naming) `JSON` `Markdown` `Threat intelligence` `Reference` - every threat group from A to Z, with every name it goes by.

<br>

## `> screens`

<p align="center"><img src="docs/media/demo.webp" width="100%" alt="A terminal asks the list four things: how large it is, who Forest Blizzard is (APT28, with all 34 other names), which groups are placed in Vietnam, and whether any name of the three catalogs is missing (none)"></p>

Four commands and what they printed on December 11, 2026 (23 seconds). The commands are typed out by the film. The answers come at the moments the recording says they came. Nothing in it is private: every word is in this repository.

<br>

## `> what_it_does`

<p align="center"><img src="docs/media/tile-every-name.webp" width="100%" alt="One group, every name: asking for Forest Blizzard gives APT28, its attribution, its 34 other names, its years, its targets and the catalogs it is in"></p>
<p align="center"><img src="docs/media/tile-placed-in.webp" width="100%" alt="Where they are placed: China 243, Russia 84, Iran 59, North Korea 33, 32 more countries 97, crime 60, other 35, not stated 556"></p>
<p align="center"><img src="docs/media/tile-catalogs.webp" width="100%" alt="Held against three catalogs: the check finds every name of MITRE ATT&CK 20.1, the MISP galaxy 361 and Microsoft's 184 actors in the list"></p>
<p align="center"><img src="docs/media/tile-the-list.webp" width="100%" alt="One page, A to Z: the start of the letter S in apts.md, each group with its country and its other names"></p>
<p align="center"><img src="docs/media/tile-the-data.webp" width="100%" alt="The list is a file: the lines of Volt Typhoon in data/groups.json, each other name with the sources it came from"></p>

<br>

## `> the_list`

| Open | To |
|:--|:--|
| [**apts.md**](apts.md) | See every group on one page, A to Z, with its country and all its other names. Search it with Ctrl+F for any name |
| [**list/**](list) | Read a group's own entry. One page for each letter: [A](list/a.md) [B](list/b.md) [C](list/c.md) [D](list/d.md) [E](list/e.md) [F](list/f.md) [G](list/g.md) [H](list/h.md) [I](list/i.md) [J](list/j.md) [K](list/k.md) [L](list/l.md) [M](list/m.md) [N](list/n.md) [O](list/o.md) [P](list/p.md) [Q](list/q.md) [R](list/r.md) [S](list/s.md) [T](list/t.md) [U](list/u.md) [V](list/v.md) [W](list/w.md) [X](list/x.md) [Y](list/y.md) [Z](list/z.md) [0-9](list/0-9.md) |
| [**data/groups.json**](data/groups.json) | Load the list into a program |
| [**docs/sources.md**](docs/sources.md) | Read how the list is kept and what its words mean |

An entry of the first list reads like this:

> **APT28**
> - **Attribution**: Russia (GRU Unit 26165)
> - **Aliases**: Fancy Bear, Sofacy, Sednit, Forest Blizzard, Strontium, IRON TWILIGHT, SNAKEMACKEREL, and 27 more
> - **Active**: 2004-Present
> - **Targets**: Government, military, elections
> - **Notable**: DNC hack (2016), Olympic Destroyer, VPNFilter
> - **Catalogs**: [MITRE ATT&CK G0007](https://attack.mitre.org/groups/G0007/) · MISP galaxy · Microsoft

A group added from a catalog says only what the catalog says, and carries the catalog's own sentence:

> **Storm-0558**
> - **Attribution**: China (suspected state sponsor)
> - **Aliases**: Antique Typhoon
> - **Targets**: Government. Named victims: United States, Germany
> - **About**: Storm-0558 is a China-based threat actor with espionage objectives. <sub>(MISP galaxy)</sub>
> - **Catalogs**: MISP galaxy · Microsoft

**Where the 1,167 groups are placed**

| | Groups | |
|:--|--:|:--|
| China | 243 | |
| Russia | 84 | |
| Iran | 59 | |
| North Korea | 33 | |
| 32 more countries | 97 | Turkey and Ukraine 8 each, Israel and Palestine 7, India and Vietnam 6, and 26 more. [All of them](apts.md#where-the-groups-are-placed) |
| Crime | 60 | Counted as crime wherever the group works from |
| Other | 35 | A region, a company for hire, or a group Microsoft is still naming |
| Not stated | 556 | No catalog names a country, and the list does not guess |

A country is where a group is said to work from. Whether a government stands behind it is said on the group's own entry, where it is known.

<br>

## `> ask_it`

The list answers from a terminal too. It needs Python 3.10 or newer and nothing else.

```bash
git clone https://github.com/Ringmast4r/APTs.git
cd APTs
python tools/apt.py "Fancy Bear"
```

| Command | What it does |
|:--|:--|
| `python tools/apt.py "Forest Blizzard"` | The group that carries this name, with everything the list says about it. `APT 28`, `apt-28` and `APT28` are the same name |
| `python tools/apt.py kitten` | When no group has exactly that name: every name that contains the word, and the group behind each |
| `python tools/apt.py --country Iran` | Every group placed in a country |
| `python tools/apt.py --count` | The size of the list |

<br>

## `> held_against_the_catalogs`

Three public catalogs were read on December 11, 2026. A script looks for every one of their names in the list.

| Catalog | What was read | Groups | Names | Groups the list did not have | Other names it added |
|:--|:--|--:|--:|--:|--:|
| [MITRE ATT&CK](https://attack.mitre.org/groups/) | Version 20.1: the groups of the Enterprise, Mobile and ICS collections that are neither revoked nor deprecated | 182 | 614 | 6 | 172 |
| [MISP galaxy](https://www.misp-galaxy.org/threat-actor/) | Version 361 of the threat-actor cluster | 1,132 | 2,560 | 939 | 1,034 |
| [Microsoft](https://learn.microsoft.com/en-us/defender-xdr/microsoft-threat-actor-naming) | `MicrosoftMapping.json`, 184 actors | 184 | 652 | 37 | 184 |
| **Together** | | | **3,826** | **982** | **1,390** |

They were read in that order, so a group that is in two catalogs counts for the first.

```bash
python tools/catalogs.py check      # reads the catalogs again and says which of their names the list does not know
python tools/catalogs.py add        # adds them to data/groups.json
python tools/build_list.py          # writes apts.md, list/ and data/stats.json again
```

`check` ends with status 0 only when no name is missing. On December 11, 2026 none of the 3,826 was.

**When a catalog entry and a group are the same.** One of them must carry the other's name: the list knows the entry's name, or the entry lists the group's name among its own. Then the catalog's other names go to that group, each marked with the catalog it came from. Two entries that only share some third name stay two groups: APT4 and APT18 share one, and are not the same group. An entry that belongs to no group becomes a group of its own, in the catalog's words. Nothing the first list said about a group was changed. [The rule in full, and what each word in an entry means](docs/sources.md).

<br>

## `> architecture`

```mermaid
%%{init: {"theme": "dark", "themeVariables": {"primaryColor": "#1a0a15", "primaryBorderColor": "#D9479F", "lineColor": "#D9479F", "clusterBkg": "#0c050a", "clusterBorder": "#5a3a4e"}}}%%
flowchart LR
    subgraph SRC["Where the names come from"]
        L["The first list<br/>185 groups, written by hand"]
        M["MITRE ATT&amp;CK 20.1<br/>182 groups"]
        G["MISP galaxy 361<br/>1,132 groups"]
        S["Microsoft's names<br/>184 actors"]
    end
    C["tools/catalogs.py<br/>check, add"]
    D[("data/groups.json<br/>1,167 groups, 2,849 names")]
    B["tools/build_list.py"]
    subgraph OUT["What you read"]
        A["apts.md<br/>every group on one page"]
        P["list/a.md ... list/z.md<br/>an entry for each group"]
        T["data/stats.json<br/>the numbers"]
    end
    Q["tools/apt.py<br/>ask for any name"]
    L --> D
    M --> C
    G --> C
    S --> C
    C --> D
    D --> B
    B --> A
    B --> P
    B --> T
    D --> Q
```

1. `data/groups.json` is the list. It holds one group after the other, with one line for each thing said about it, so a change shows as one changed line.
2. `tools/catalogs.py` downloads the three catalogs, reads their groups and names, and compares. `check` only reports. `add` writes new groups and new names into the data file and notes in `data/catalogs.json` what it read and when.
3. `tools/build_list.py` writes the pages from the data file: `apts.md`, the 27 pages in `list/`, and `data/stats.json` with the numbers this README and its pictures quote.
4. `tools/apt.py` reads the data file and answers from a terminal.
5. Nothing runs by itself and nothing is stored anywhere else. There is no database and no server.

<br>

## `> tech_stack --full`

| Layer | What | Version here | What it does |
|:--|:--|:--|:--|
| The list | [`data/groups.json`](data/groups.json) | 2.0.0, December 11, 2026 | 1,167 groups: name, attribution, countries, other names and where each came from, years, targets, the catalogs it is in |
| The tools | Python, standard library only | Run here on 3.10.11 and 3.13.17 | [`tools/catalogs.py`](tools/catalogs.py), [`tools/build_list.py`](tools/build_list.py), [`tools/apt.py`](tools/apt.py), with what they share in [`tools/aptlib.py`](tools/aptlib.py) |
| Catalog 1 | [MITRE ATT&CK](https://github.com/mitre-attack/attack-stix-data), STIX 2.1 | 20.1 | Enterprise, Mobile and ICS collections: 182 groups |
| Catalog 2 | [MISP galaxy](https://github.com/MISP/misp-galaxy), `clusters/threat-actor.json` | 361 | 1,132 groups |
| Catalog 3 | [Microsoft](https://github.com/microsoft/mstic), `MicrosoftMapping.json` | No version number. The SHA-256 of the file read begins `2c178d8bc657` | 184 actors |
| The pages | GitHub Markdown | | `apts.md` and `list/`, written by `build_list.py` |
| Flags | [flag-icons](https://github.com/lipis/flag-icons) | 36 SVG files | A flag beside each country |
| Pictures | [three.js](https://threejs.org/) r180, [Playwright](https://playwright.dev/python/) 1.60, Pillow 13, NumPy 2.4 | Python 3.13 | [`tools/readme/`](tools/readme): the moving picture, the tiles and the film, all drawn offline from files in this repository |

**Files worth opening**

| File | What is in it |
|:--|:--|
| [`apts.md`](apts.md) | The whole list on one page |
| [`data/groups.json`](data/groups.json) | The same list for a program |
| [`data/catalogs.json`](data/catalogs.json) | Which version of each catalog was read, on which day, and what it added |
| [`tools/catalogs.py`](tools/catalogs.py) | How a catalog entry is matched to a group, with comments |
| [`docs/sources.md`](docs/sources.md) | The rule in words, what each word in an entry means, and the catalogs' notices |
| [`tools/readme/record_demo.py`](tools/readme/record_demo.py) | Records what the tools print, with the time of every line, for the pictures |

**How it is checked.** There is no build. `python tools/catalogs.py check` is the test for the list: status 0 means every name in all three catalogs is in it. On December 11, 2026 it found all 3,826. `python tools/build_list.py` writes the pages again from the data file. The pictures are made with `record_demo.py`, then `capture_demo.py`, `capture_tiles.py` and `render_hero.py` in `tools/readme/`. The globe in the moving picture has exactly as many lights as the list has groups: the scene stops if the two numbers differ.

<br>

## `> good_to_know`

- **Read every line as "reported as".** Who is behind a group is seldom certain and often disputed. This list repeats what its sources say. Nobody here has checked any attribution.
- **Two names are seldom exactly the same people.** One company's group is often a part of another's. Where a catalog joins two names, the list joins them too. Where no catalog does, the list may hold two entries for the same people.
- **"Not stated" means not stated.** 556 groups have no country in any of the three catalogs, and the list does not guess one. What kind of group it is, the entry says in the catalog's own sentence.
- **Names are printed as the catalogs print them,** crude ones too: a name you cannot search for is no use in a reference.
- **For defence, research and authorized testing.** Knowing who a name belongs to is where an investigation starts. Nothing here helps anyone break into anything.
- **Whose work this is.** The scripts in `tools/` are under the [MIT licence](LICENSE). The list and the pictures are not. Parts of the list come from MITRE ATT&CK®: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation. Other parts come from the MISP galaxy (CC0 1.0) and from Microsoft's threat actor names (CC BY 4.0). The flags are from flag-icons (MIT). The full notices are in [docs/sources.md](docs/sources.md). The pictures belong to Ringmast4r: see [`docs/media/LICENSE.txt`](docs/media/LICENSE.txt). None of those projects has looked at this list, and it is not from any of them.

<br>

## `> related_projects`

| | |
|:--|:--|
| [**FED**](https://github.com/Ringmast4r/FED) | The Global Intelligence Rolodex: reference databases of intelligence entities by country. The agencies, where this list has the groups |
| [**Surveillance-Industry**](https://github.com/Ringmast4r/Surveillance-Industry) | Country-by-country dossiers on the global surveillance industry, spyware vendors and state agencies |
| [**DEATH_STAR**](https://github.com/Ringmast4r/DEATH_STAR) | Shows the attacks on your own network on a 3D globe in the terminal, from your firewall's log |

<p align="center"><img src="docs/media/foot.webp" width="100%" alt="APT // Master List · Ringmast4r · 1,167 groups · every name they go by"></p>
