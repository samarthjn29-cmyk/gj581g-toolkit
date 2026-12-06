import re
D="/mnt/user-data/uploads/Decked out Data/"
log=open(D+"ACTIVITY_LOG.md",encoding="utf-8").read().split("\n")
arch=open(D+"ACTIVITY_LOG_ARCHIVE.md",encoding="utf-8").read().split("\n")
e1204=open("entry_1204.txt",encoding="utf-8").read().rstrip("\n")
hi=log.index("## Entries (newest first)")
head=log[:hi+1]
old=[l for l in log[hi+1:] if l.startswith("- 20")]
other=[l for l in log[hi+1:] if l.strip() and not l.startswith("- 20")]
assert not other, other
assert len(old)==33 and old[0].startswith("- 2026-12-03 18:00")
moved=[e1204]+old   # project master has the 12-04 entry on top; G: mirror lacked it
assert len(moved)==34
new_entry=open("entry_1206.txt",encoding="utf-8").read().rstrip("\n")
newlog="\n".join(head+[new_entry])+"\n"
ai=arch.index("## Entries from 27-29 Nov 2026")
sec=["## Entries from 30 Nov - 4 Dec 2026"]+moved+[""]
newarch="\n".join(arch[:ai]+sec+arch[ai:])
open("ACTIVITY_LOG.new.md","w",encoding="utf-8").write(newlog)
open("ACTIVITY_LOG_ARCHIVE.new.md","w",encoding="utf-8").write(newarch)
# verification: every moved line is present verbatim in the new archive; archive grew by exactly the moved text
for l in moved: assert l in newarch.split("\n")
print(len(newlog),len(newarch),len("\n".join(arch)))
