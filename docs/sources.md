# How the list is kept, and what its words mean

[The whole list on one page](../apts.md) · [README](../README.md)

## What the list is made from

| Part | What it is | As read on December 11, 2026 |
|:--|:--|:--|
| **The first list** | 185 groups, each written by hand with an attribution, its other names, the years it has been active and what it goes after. In this repository since November 10, 2025 | 185 groups |
| [**MITRE ATT&CK**](https://attack.mitre.org/groups/) | The groups of the Enterprise, Mobile and ICS collections, from [attack-stix-data](https://github.com/mitre-attack/attack-stix-data). Groups marked revoked or deprecated are left out | Version 20.1: 182 groups, 614 names |
| [**MISP galaxy**](https://www.misp-galaxy.org/threat-actor/) | The threat-actor cluster of the MISP project, [`clusters/threat-actor.json`](https://github.com/MISP/misp-galaxy/blob/main/clusters/threat-actor.json) | Version 361: 1,132 groups, 2,560 names |
| [**Microsoft**](https://learn.microsoft.com/en-us/defender-xdr/microsoft-threat-actor-naming) | The names Microsoft gives threat actors, with the names other companies use for them, [`MicrosoftMapping.json`](https://github.com/microsoft/mstic/blob/master/PublicFeeds/ThreatActorNaming/MicrosoftMapping.json) | 184 actors, 652 names |

Together: **1,167 groups under 2,849 names.** 982 of the groups were added on December 11, 2026. Two groups of the first list are in none of the three catalogs.

## When a catalog entry and a group are the same

[`tools/catalogs.py`](../tools/catalogs.py) decides, and the rule is short:

- A catalog entry belongs to a group in the list when one of them carries the other's name: the list knows the entry's name (as a group's name or as one of its other names), or the entry lists the group's name among its own other names.
- Then every other name the catalog has for it is added to that group. Each added name is marked with the catalog it came from (`alias_sources` in the data file).
- Two entries that only share some third name stay two groups. APT4 and APT18 share one, and are not the same group.
- An entry that belongs to no group becomes a group of its own, in the catalog's words.
- Nothing the first list says about a group is changed.

Spelling does not count: `APT 28`, `APT-28` and `apt28` are one name, and so are `Equation` and `Equation Group`.

So the list can hold two entries for what may be the same people, where no catalog says they are. And where a catalog joins two names, the list joins them too, right or wrong. Names from different companies seldom cover exactly the same activity: one company's group is often a part of another's.

## What the words mean

| Word | In a group of the first list | In a group added from a catalog |
|:--|:--|:--|
| **Attribution** | The list's own words, such as `Russia (GRU Unit 26165)` or `Cybercrime (Ransomware)` | The country in the MISP entry (`country`), with `(suspected state sponsor)` when the entry names that country as the sponsor (`cfr-suspected-state-sponsor`). For a Microsoft name, Microsoft's own words: a country, `Financially motivated`, `Private sector offensive actor`, `Influence operations`, or `Group in development`, which is what Microsoft calls a cluster it has not finished naming (the `Storm-` numbers). `Not stated` when no catalog names anything |
| **Aliases** | The list's names, then the names the catalogs add | The catalog's other names |
| **Active** | The list's own years | `Since` and a year, when the catalog's description says the group has been active since then |
| **Targets** | The list's own words | The sectors and the victims the MISP entry names. Left out when it names none |
| **Notable** | The list's own words | Not used |
| **About** | Not used | The first sentence or two of the catalog's description, at most 240 letters, unchanged |
| **Catalogs** | Where the group is found: the MITRE ATT&CK number with a link, MISP galaxy, Microsoft | The same |

A flag is shown where a country is named. A country is where a group is said to work from. It says a government is behind the group only where the entry's words say so.

**Counting.** Each group is counted once. A group with a country is counted under that country (under the first, if two are named). A criminal group is counted as crime, wherever it works from. A group placed in a region, called a company for hire, or still being named by Microsoft is counted as other.

**What this list is not.** It repeats what its sources say. Nobody here has checked who is behind any group, and attribution is often disputed. Read every line as "reported as".

Some names in the catalogs are numbers from another catalog (the MISP galaxy lists MITRE's `G0007` as a name of APT28). They are kept, so a search for the number finds the group.

## Keeping it current

```bash
python tools/catalogs.py check      # reads the three catalogs again; says which of their names the list does not know
python tools/catalogs.py add        # adds them to data/groups.json
python tools/build_list.py          # writes apts.md, list/ and data/stats.json again
```

`check` ends with status 0 only when no name is missing. The catalogs are kept in the system's temporary folder (about 70 MB) and read from there the next time; delete the folder `apts-catalogs` there to read them fresh.

To change what the list says about a group, edit its lines in [`data/groups.json`](../data/groups.json) and run `build_list.py`. `apts.md` and the pages in `list/` are written by the script: a change made there is lost on the next run.

## Notices

**The scripts.** The Python files in `tools/` are under the [MIT licence](../LICENSE). That licence does not cover what the list says, whose notices follow, or the pictures ([`docs/media/LICENSE.txt`](media/LICENSE.txt)).

**MITRE ATT&CK.** Parts of this list (group names, other names, group numbers and the sentences marked MITRE ATT&CK) come from MITRE ATT&CK®.

> The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.
>
> "© 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation."
>
> MITRE does not claim ATT&CK enumerates all possibilities for the types of actions and behaviors documented as part of its adversary model and framework of techniques. Using the information contained within ATT&CK to address or cover full categories of techniques will not guarantee full defensive coverage as there may be undisclosed techniques or variations on existing techniques not documented by ATT&CK.
>
> ALL DOCUMENTS AND THE INFORMATION CONTAINED THEREIN ARE PROVIDED ON AN "AS IS" BASIS AND THE CONTRIBUTOR, THE ORGANIZATION HE/SHE REPRESENTS OR IS SPONSORED BY (IF ANY), THE MITRE CORPORATION, ITS BOARD OF TRUSTEES, OFFICERS, AGENTS, AND EMPLOYEES, DISCLAIM ALL WARRANTIES, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTY THAT THE USE OF THE INFORMATION THEREIN WILL NOT INFRINGE ANY RIGHTS OR ANY IMPLIED WARRANTIES OF MERCHANTABILITY OR FITNESS FOR A PARTICULAR PURPOSE.

**MISP galaxy.** Group names, other names, countries, sectors, victims and the sentences marked MISP galaxy come from the MISP galaxy, which its authors offer under [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/legalcode) or a 2-clause BSD licence. Copyright (c) 2015-2018 Alexandre Dulaunoy, CIRCL - Computer Incident Response Center Luxembourg, Andras Iklody, Raphael Vinot, Deborah Servili; 2016-2018 various contributors to MISP Project.

**Microsoft.** Microsoft's actor names, their origins and the other names it lists come from `MicrosoftMapping.json` in the [microsoft/mstic](https://github.com/microsoft/mstic) repository, whose licence file is Creative Commons Attribution 4.0 International.

**Flags.** The flags in `docs/flags` are from [flag-icons](https://github.com/lipis/flag-icons) (MIT licence, in that folder).

None of these projects has looked at this list, and it is not from any of them.
