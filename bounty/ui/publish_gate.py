"""Publish gate (Nikko, Dec 14): the Finder publishes only over a clean, committed acceptance run. Exit 0 = publishable; anything else blocks.
Usage: python3 publish_gate.py [acceptance_file]   (default: the committed bounty/data/acceptance_run.md at HEAD)"""
import os, re, subprocess, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
def gate(txt, dirty=""):
    m = re.findall(r"^TOTAL: (\d+) PASS / (\d+) FAIL", txt, re.M)
    fails = [l for l in txt.splitlines() if l.startswith("FAIL")]
    if not m: return "BLOCKED: no acceptance aggregate"
    if int(m[-1][1]) or fails: return "BLOCKED: acceptance has failures: " + "; ".join(f[:160] for f in fails[:10])
    if dirty: return "BLOCKED: uncommitted changes in engine / envelope / rules / guard / ui: " + dirty[:400]
    return f"PUBLISHABLE: {m[-1][0]} PASS / 0 FAIL"
if __name__ == "__main__":
    if len(sys.argv) > 1: txt, dirty = open(sys.argv[1]).read(), ""
    else:
        txt = subprocess.run(["git", "-C", R, "show", "HEAD:bounty/data/acceptance_run.md"], capture_output=True, text=True).stdout
        dirty = subprocess.run(["git", "-C", R, "status", "--porcelain", "--", "engine", "envelope", "rules", "guard", "snapshot/build.py", "snapshot/tiles.py", "ui/build_ui.py", "ui/out/index.html"], capture_output=True, text=True).stdout.strip()
    v = gate(txt, dirty); print(v); sys.exit(0 if v.startswith("PUBLISHABLE") else 1)
