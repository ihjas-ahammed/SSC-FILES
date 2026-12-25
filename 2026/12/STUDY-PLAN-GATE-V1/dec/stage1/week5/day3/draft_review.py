"""Draft day<N>_review.md of a finished day from the reader's cloud data (GET only, nothing is written to the cloud).

    python3 draft_review.py ../day3            print the draft
    python3 draft_review.py ../day3 --write    write ../day3/day3_review.md (never over an existing file)

The scores, the wrong and blank items with choice and key, the typed notes, the kept terms, the study time and (when
the day has one) the attempt log are filled in. The lines with TODO need a person or Claude: the idea that was missed.
"""
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

HOST = "https://data-science-ef878-default-rtdb.firebaseio.com"


def get(path):
    with urllib.request.urlopen("%s/%s.json" % (HOST, path), timeout=30) as r:
        return json.load(r) or {}


def when(ms):
    return time.strftime("%-d %B, %H:%M", time.localtime(ms / 1000))


def main():
    day = Path(sys.argv[1]).resolve()
    conf = (day / "build_reader.py").read_text()
    val = lambda k: re.search(r'^%s = "([^"]+)"' % k, conf, re.M)[1]      # noqa: E731
    cloud, part, label = val("CLOUD_PATH"), val("PART_ID"), val("DAYLABEL")
    html = (day / "reader/index.html").read_text().replace('\\"', '"')
    keys = {m[1]: (m[2], m[3], m[4]) for m in re.finditer(r'id="(%s-\d+-\d+)" data-(key|nat)="([^"]*)"((?: data-ordered="1"| data-\w+="[^"]*")*)' % part, html)}
    names = re.findall(r'^    \("([\w-]+)", ', conf[conf.index("LESSONS = ("):], re.M)[:4]
    titles = [(day / (n + ".md")).read_text().split("\n", 1)[0][2:].strip() for n in names]
    state, notes, log = get(cloud + "/universal"), get(cloud + "/notes"), get(cloud + "/attempts")
    ses = [s for s in get("gate_sessions").values() if s.get("day") == label and s.get("e")]
    q, lab, done = state.get("q", {}), state.get("lab", {}), state.get("done", {})
    live = [n for n in notes.values() if n and not n.get("del") and (n.get("text") or "").strip()]
    rows, parts, right_all, n_all = [], [], 0, 0
    for s, title in enumerate(titles, 1):
        ids = sorted((k for k in keys if k.startswith("%s-%d-" % (part, s))), key=lambda k: int(k.rsplit("-", 1)[1]))
        gate, prac, checks = ids[0], ids[-4:], ids[1:-4]
        ok = lambda k: q.get(k, {}).get("ok") == 1      # noqa: E731
        right = sum(map(ok, ids))
        right_all, n_all = right_all + right, n_all + len(ids)
        rows.append("| %d. %s | %s | %d / %d | %d / 4 | %d / %d | %s |" % (
            s, title, "✓" if ok(gate) else "✗", sum(map(ok, checks)), len(checks), sum(map(ok, prac)), right, len(ids),
            when(done["%s-%d" % (part, s)]) if done.get("%s-%d" % (part, s)) else "not done"))
        out = ["# %d. %s" % (s, title), ""]
        for tag in ("createday", "review"):
            mine = sorted((n for n in live if n.get("sid") == "%s-%d" % (part, s) and n.get("tag") == tag), key=lambda n: n["t"])
            out += ["+%s: %s  (at: %s)" % (tag, re.sub(r"\s*\n\s*", " ", n["text"]).strip(), n.get("topic", "")) for n in mine] + ([""] if mine else [])
        bad = [k for k in ids if not ok(k)]
        out += ["Database: %d of %d right. %s" % (right, len(ids), "TODO: the common idea that was missed:" if bad else ""), ""]
        for k in bad:
            kind, key, _ = keys[k]
            c = str(q.get(k, {}).get("c") or "")
            tries = [a for a in log.values() if a.get("q") == k]
            out.append("- %s: %s; key %s.%s TODO" % (lab.get(k, k), ("entered %s" if kind == "nat" else "chose %s") % c if c else "left blank", key,
                                                     " Attempts: %s." % ", ".join(str(a.get("c") or "blank") for a in sorted(tries, key=lambda a: a["t"])) if len(tries) > 1 else ""))
        out += [""] * bool(bad) + ["Problems: %s" % (", ".join("Q%d" % (i + 1) for i, k in enumerate(prac) if not ok(k)) or "none"), ""]
        parts.append("\n".join(out))
    minutes = round(sum(s["e"] - s["s"] for s in ses) / 60000)
    again = sorted({a["q"] for a in log.values() if a.get("ok") == 0 and any(b.get("q") == a["q"] and b.get("ok") == 1 for b in log.values())})
    rest = [n for n in live if n.get("tag") != "term" and n.get("sid") not in {"%s-%d" % (part, s) for s in (1, 2, 3, 4)}]
    head = ["# Week %s, Day %s review" % re.search(r"W(\d+)D(\d+)", label).groups(), "",
            "Written from the reader's cloud data (`%s` and `gate_sessions`, read on %s). The notes are copied as they were typed. **%d right of %d.** %s" % (
                cloud, time.strftime("%-d %B %Y at %H:%M"), right_all, n_all, "" if len(done) >= 4 else "**The day is not finished: %d of 4 sections are done.**" % len(done)), "",
            "| Section | GATE | Checks | Practice | Total | Done |", "| --- | :-: | :-: | :-: | :-: | :-: |"] + rows + ["",
            "The timer total is %d h %d min in %d sessions." % (minutes // 60, minutes % 60, len(ses)), ""]
    tail = ["# Whole day (from the database)", ""] + ["+%s: %s" % (n.get("tag"), n["text"].strip()) for n in rest] + [
            "- **Terms kept by the student:** %s." % (", ".join(sorted(n.get("term", "") for n in live if n.get("tag") == "term")) or "none"),
            "- **Wrong first, right later:** %s." % (", ".join(lab.get(k, k) + " (section %s)" % k.split("-")[1] for k in again) or "none in the log"), "- TODO: what this means for the next day", ""]
    text = "\n".join(head) + "\n" + "\n".join(parts) + "\n" + "\n".join(tail)
    target = day / ("%s_review.md" % day.name)
    if "--write" not in sys.argv:
        print(text)
    elif target.exists():
        sys.exit("%s exists already: not touched" % target)
    else:
        target.write_text(text)
        print("wrote", target)


if __name__ == "__main__":
    main()
