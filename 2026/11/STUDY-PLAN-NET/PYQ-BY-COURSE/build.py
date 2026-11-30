"""Build entrance discussion sheet from template.html.

Usage: python3 build.py <out.html> [title] [subtitle] [json_path]
Puts ALL questions in one continuous list with no class/home split.
"""
import html, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))

def opts_html(opts):
    if not opts:
        return ""
    return '<div class="opt-grid">' + "".join(f'<div class="opt-item">{o}</div>' for o in opts) + "</div>"

def card(n, it):
    tag = f'<div class="q-tag"><span class="badge badge-exam">{html.escape(it["tag"])}</span></div>' if it.get("tag") else ""
    return (f'<div class="q-card"><div class="q-header"><span class="q-num">Q.{n}</span>'
            f'<span class="q-text">{it["text"]}</span>{opts_html(it.get("options", []))}'
            f'{tag}</div></div>')

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 build.py <out.html> [title] [subtitle] [json_path]")
        sys.exit(1)

    out = sys.argv[1]
    title = sys.argv[2] if len(sys.argv) > 2 else "Mathematical Methods of Physics"
    subtitle = sys.argv[3] if len(sys.argv) > 3 else "CSIR NET Physical Sciences · Part B (Core) · Unit I"
    
    if len(sys.argv) > 4:
        json_path = sys.argv[4]
    else:
        candidate = os.path.join(HERE, "mathematical-methods-core.json")
        json_path = candidate if os.path.exists(candidate) else os.path.join(HERE, "questions.json")

    with open(json_path, encoding="utf-8") as fp:
        items = json.load(fp)

    with open(os.path.join(HERE, "template.html"), encoding="utf-8") as fp:
        tpl = fp.read()

    questions_html = "".join(card(i + 1, it) for i, it in enumerate(items))

    doc = (tpl.replace("{{QUESTIONS}}", questions_html)
              .replace("{{QUESTION_COUNT}}", str(len(items)))
              .replace("{{SUBTITLE}}", html.escape(subtitle))
              .replace("{{TITLE}}", html.escape(title))
              .replace("{{MAIN_TITLE}}", html.escape(title)))

    with open(out, "w", encoding="utf-8") as f:
        f.write(doc)
    print(f"Written {out} with {len(items)} questions (one continuous list)")

if __name__ == "__main__":
    main()
