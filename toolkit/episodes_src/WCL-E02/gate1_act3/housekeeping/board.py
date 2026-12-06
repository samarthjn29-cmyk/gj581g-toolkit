D="/mnt/user-data/uploads/Decked out Data/"
b=open(D+"PRODUCTION.md",encoding="utf-8").read()
a=open("ACTIVITY_LOG_ARCHIVE.new.md",encoding="utf-8").read()
# 1. Now section
i=b.index("## Now\n"); j=b.index("## Backlog")
now=("## Now\n"
"1. **Where Colour Lives, episode 2 \"What Was Really Wrong With Dalton's Eyes\" (WCL-E02): act 3 \"Three numbers\" Gate 1 is built (6 Dec 2026): Decision pending (Sam).** Beat_Sheet rows 160-238, 79 beats, 204.12 s, fact-check 2 applied, Registry_Check 216 VALID / 21 FIX (new or Spec Ready sources only); new sources SRC-131..140 wait for his veto, SRC-141..143 are screen recordings for Gate 2. Next: his verdict, then Gate 2 in a new session. Acts 1-2 status: project `claude/E02_ACT1_V6_HANDOFF.md`, `claude/E02_ACT2_HANDOFF.md` (act 2 Gate 3 approved 4 Dec).\n"
"2. **Where Colour Lives, episode 1 \"The Man Who Saw Pink\" (WCL-E01): all seven acts locked** (act 7 v3, 1 Dec). Next: the joined episode (First-Time Viewer cold watch, packaging), in a new session.\n"
"3. **Open from earlier sound studies:** small-sound density and cuts-on-the-beat options wait for Sam (the series motif is on hold: \"None for now\"). History of the episode 1 build: ACTIVITY_LOG_ARCHIVE.md.\n")
b=b[:i]+now+b[j:]
# 2. Hand-off: new line on top, oldest line to the archive
h0="- 1 Dec 2026 18:50 (mechanism study done, motif on hold):"
k=b.index(h0); k2=b.index("\n",k)
old_line=b[k:k2]
b=b[:k]+b[k2+1:]
new="- 6 Dec 2026 19:00 (WCL-E02 act 3 Gate 1 built): 79 beats in Beat_Sheet rows 160-238 (204.12 s), fact-check 2 applied (92 items: 79 PASS, 7 FIX, 5 CHECK, 1 WRONG), Registry_Check 216 VALID / 21 FIX (new or Spec Ready only); files in toolkit episodes_src/WCL-E02/gate1_act3/ and director/ep02-act03_plan.md. Decision pending: Sam's Gate 1 verdict and the new sources SRC-131..140 (SRC-141..143 are screen recordings for Gate 2). Next, in a new session: record the verdict here, register or activate the new sources, then act 3 Gate 2.\n"
m=b.index("- 1 Dec 2026 20:45 (objects pieces Active")
b=b[:m]+new+b[m:]
assert b.count("\n- ")>0
open("PRODUCTION.new.md","w",encoding="utf-8").write(b)
# archive: add the moved hand-off line at the top of "Board hand-off lines"
hk="## Board hand-off lines (moved from PRODUCTION.md, newest first)\n"
assert a.count(hk)==1
a=a.replace(hk,hk+old_line+"\n")
open("ACTIVITY_LOG_ARCHIVE.new.md","w",encoding="utf-8").write(a)
print(len(b),len(a)); print(old_line[:90])
