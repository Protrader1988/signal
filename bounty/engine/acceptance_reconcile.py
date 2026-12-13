"""Reconcile an acceptance_run.md: its printed aggregate must equal the PASS / FAIL lines the file itself contains.
Exit 1 (and print the mismatch) if it does not. Run by full_run.sh after writing, and by CI before pushing."""
import re, sys
p = sys.argv[1] if len(sys.argv) > 1 else "bounty/data/acceptance_run.md"
t = open(p).read().splitlines()
np_, nf = sum(l.startswith("PASS") for l in t), sum(l.startswith("FAIL") for l in t)
tot = [l for l in t if l.startswith("TOTAL:")]
m = re.match(r"TOTAL: (\d+) PASS / (\d+) FAIL", tot[-1]) if tot else None
ok = len(tot) == 1 and m and (int(m.group(1)), int(m.group(2))) == (np_, nf)
print(f"RECONCILE {'OK' if ok else 'MISMATCH'}: aggregate {tot[-1][:40] if tot else 'missing'}; file holds {np_} PASS lines, {nf} FAIL lines; {len(tot)} aggregate line(s)")
sys.exit(0 if ok else 1)
