#!/usr/bin/env python3
"""Keep the production board and the activity log small, on local copies.

Why: project_write can only upload a file that fits one read (about 25k tokens),
and every session reads the board and the log at catch-up. A 66 KB board could
not be written any more (7 Dec 2026). This tool keeps both files small and moves
what it removes, word for word, into an archive file.

Work on local copies: project_read the board, save it to a file, run the tool,
then project_write the file back with local_path. Every write is a temp file
plus os.replace, so a failure never truncates the file.

  board_tool.py check BOARD [--max-kb 30] [--days 14] [--keep-handoff 3]
      size, hand-off lines over the limit, standing decisions older than --days
  board_tool.py rotate BOARD ARCHIVE [--days 14] [--keep-handoff 3] [--dry-run]
      moves old standing decisions and surplus hand-off lines to ARCHIVE
  board_tool.py handoff BOARD ARCHIVE "line" [--keep-handoff 3]
      puts a new hand-off line on top, then moves the surplus lines
  board_tool.py log-line LOG "line"
      puts a new entry on top of "Entries (newest first)"
  board_tool.py rotate-log LOG ARCHIVE [--days 1] [--dry-run]
      moves entries older than --days days to ARCHIVE (newest first)

Add --today YYYY-MM-DD to any command to pretend it is another day.
A line counts as dated when it starts "- 7 Dec 2026" (board) or "- 2026-12-07" (log).
Exit code 1 when `check` finds something to do.
"""
import argparse, datetime as dt, os, re, sys

MONTHS = {m: i for i, m in enumerate(
    "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
BOARD_DATE = re.compile(r"^- (\d{1,2}) (%s) (\d{4})\b" % "|".join(MONTHS))
LOG_DATE = re.compile(r"^- (\d{4})-(\d{2})-(\d{2}) \d{2}:\d{2}")
SEC_DECISIONS = "## Standing decisions"
SEC_HANDOFF = "## Hand-off"


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read().split("\n")


def write(path, lines):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    os.replace(tmp, path)


def board_date(line):
    m = BOARD_DATE.match(line)
    return dt.date(int(m.group(3)), MONTHS[m.group(2)], int(m.group(1))) if m else None


def log_date(line):
    m = LOG_DATE.match(line)
    return dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3))) if m else None


def section(lines, prefix):
    """(start, end) of the section whose heading starts with prefix; end is the next '## '."""
    for i, l in enumerate(lines):
        if l.startswith(prefix):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("## "):
                j += 1
            return i, j
    sys.exit("no section starting %r" % prefix)


def old_decisions(lines, cutoff):
    s, e = section(lines, SEC_DECISIONS)
    return [i for i in range(s + 1, e)
            if (d := board_date(lines[i])) is not None and d < cutoff]


def surplus_handoff(lines, keep):
    s, e = section(lines, SEC_HANDOFF)
    dated = [i for i in range(s + 1, e) if board_date(lines[i]) is not None]
    return dated[keep:]


def add_to_archive(archive, heading, moved):
    """Insert '## heading' + moved lines before the first '## ' of the archive (or at its end)."""
    lines = read(archive) if os.path.exists(archive) else ["# Archive", ""]
    at = next((i for i, l in enumerate(lines) if l.startswith("## ")), len(lines))
    block = [heading] + moved + [""]
    write(archive, lines[:at] + block + lines[at:])


def cmd_check(a):
    lines = read(a.board)
    size = os.path.getsize(a.board)
    today = a.today
    cutoff = today - dt.timedelta(days=a.days)
    od, sh = old_decisions(lines, cutoff), surplus_handoff(lines, a.keep_handoff)
    print("board %s: %.1f KB (limit %d KB)%s" % (
        a.board, size / 1024, a.max_kb, "  OVER" if size > a.max_kb * 1024 else ""))
    print("standing decisions older than %d days: %d" % (a.days, len(od)))
    for i in od[:10]:
        print("   ", lines[i][:90])
    print("hand-off lines over %d: %d" % (a.keep_handoff, len(sh)))
    sys.exit(1 if (size > a.max_kb * 1024 or od or sh) else 0)


def do_rotate_board(lines, archive, days, keep, today, dry):
    cutoff = today - dt.timedelta(days=days)
    od = old_decisions(lines, cutoff)
    sh = surplus_handoff(lines, keep)
    print("moving %d standing decisions, %d hand-off lines" % (len(od), len(sh)))
    if dry or not (od or sh):
        return lines
    stamp = today.isoformat()
    if od:
        add_to_archive(archive, "## Standing decisions moved %s (newest first)" % stamp,
                       [lines[i] for i in od])
    if sh:
        add_to_archive(archive, "## Hand-off lines moved %s (newest first)" % stamp,
                       [lines[i] for i in sh])
    drop = set(od) | set(sh)
    return [l for i, l in enumerate(lines) if i not in drop]


def cmd_rotate(a):
    lines = do_rotate_board(read(a.board), a.archive, a.days, a.keep_handoff, a.today, a.dry_run)
    if not a.dry_run:
        write(a.board, lines)
        print("board now %.1f KB" % (os.path.getsize(a.board) / 1024))


def cmd_handoff(a):
    lines = read(a.board)
    s, e = section(lines, SEC_HANDOFF)
    lines.insert(s + 1, a.line if a.line.startswith("- ") else "- " + a.line)
    # a new line never moves older decisions: days is huge so only surplus hand-off lines go
    lines = do_rotate_board(lines, a.archive, 36500, a.keep_handoff, a.today, False)
    write(a.board, lines)
    print("board now %.1f KB" % (os.path.getsize(a.board) / 1024))


def entries_start(lines):
    for i, l in enumerate(lines):
        if l.startswith("## Entries"):
            return i + 1
    sys.exit("no '## Entries' heading")


def cmd_log_line(a):
    lines = read(a.log)
    lines.insert(entries_start(lines), a.line if a.line.startswith("- ") else "- " + a.line)
    write(a.log, lines)
    print("log now %.1f KB" % (os.path.getsize(a.log) / 1024))


def cmd_rotate_log(a):
    lines = read(a.log)
    s = entries_start(lines)
    cutoff = a.today - dt.timedelta(days=a.days)
    old = [i for i in range(s, len(lines)) if (d := log_date(lines[i])) is not None and d < cutoff]
    print("moving %d entries older than %s" % (len(old), cutoff))
    if a.dry_run or not old:
        return
    arch = read(a.archive) if os.path.exists(a.archive) else ["# Activity log archive", "",
                                                              "## Entries (newest first)"]
    at = entries_start(arch)
    write(a.archive, arch[:at] + [lines[i] for i in old] + arch[at:])
    drop = set(old)
    write(a.log, [l for i, l in enumerate(lines) if i not in drop])
    print("log now %.1f KB" % (os.path.getsize(a.log) / 1024))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, fn, *pos, **opts):
        sp = sub.add_parser(name)
        for x in pos:
            sp.add_argument(x)
        sp.add_argument("--today", type=dt.date.fromisoformat, default=dt.date.today())
        for k, v in opts.items():
            if v is True:
                sp.add_argument("--" + k.replace("_", "-"), action="store_true")
            else:
                sp.add_argument("--" + k.replace("_", "-"), type=int, default=v)
        sp.set_defaults(fn=fn)

    add("check", cmd_check, "board", max_kb=30, days=14, keep_handoff=3)
    add("rotate", cmd_rotate, "board", "archive", days=14, keep_handoff=3, dry_run=True)
    add("handoff", cmd_handoff, "board", "archive", "line", keep_handoff=3)
    add("log-line", cmd_log_line, "log", "line")
    add("rotate-log", cmd_rotate_log, "log", "archive", days=1, dry_run=True)
    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
