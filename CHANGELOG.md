# Changelog

- **2.0.0** (December 11, 2026): the list was held against MITRE ATT&CK 20.1, the MISP galaxy 361 and Microsoft's threat actor names, and everything they had that it did not was added: 982 groups (6, 939 and 37) and 1,390 other names for groups already in it. 1,167 groups under 2,849 names. The list is now a data file, `data/groups.json`, and the pages are written from it: `apts.md` has every group on one page, `list/` has an entry for each. New: `tools/apt.py` looks a group up by any name, `tools/catalogs.py` reads the catalogs again and says what is missing. Nothing the first list said about its 185 groups was changed. New README. The scripts are under the MIT licence.
- **1.0.0** (November 10, 2025): the first list. 185 groups on one page, written by hand.
