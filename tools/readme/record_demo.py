"""Records the tools at work for the README's pictures: every line they print, with the moment it came.

  py -3.13 -B record_demo.py      writes demo-run.tsv: the number of the command, seconds since it started, a tab, the line.
                                  A line with -1 seconds is the command itself, as you would type it

capture_demo.py plays the recording back into a terminal window and films it; the tiles show parts of it.
The catalog check reads the three catalogs from the internet the first time (about 70 MB) and from its folder after that.
A run in which a command fails is not kept.
"""
import subprocess
import sys
import time

from render_hero import HERE, ROOT

COMMANDS = [
    ["tools/apt.py", "--count"],
    ["tools/apt.py", "Forest Blizzard"],
    ["tools/apt.py", "--country", "Vietnam"],
    ["tools/catalogs.py", "check"],
]


def shown(args):
    return "python " + " ".join(f'"{a}"' if " " in a else a for a in args)


def main():
    rows = []
    for k, args in enumerate(COMMANDS):
        rows.append((k, -1.0, shown(args)))
        start = time.perf_counter()
        run = subprocess.Popen([sys.executable, "-B", "-u", *args], cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8")
        for line in run.stdout:
            rows.append((k, time.perf_counter() - start, line.rstrip("\n")))
        if run.wait():
            sys.exit(f"{shown(args)} ended with status {run.returncode}; nothing was recorded")
    (HERE / "demo-run.tsv").write_text("".join(f"{k}\t{t:.2f}\t{line}\n" for k, t, line in rows), encoding="utf-8", newline="\n")
    print(f"recorded {len(COMMANDS)} commands, {sum(1 for r in rows if r[1] >= 0)} lines")


if __name__ == "__main__":
    main()
