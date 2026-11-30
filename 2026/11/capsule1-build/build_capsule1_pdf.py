#!/usr/bin/env python3
"""
Merge Capsule 1 (L1.0) textbook cutouts across all 8 GATE DA subjects into one PDF.

Usage:
  # Option A: Point to your local SSC-FILES/TEXTBOOKS folder (no download needed)
  python3 build_capsule1_pdf.py --books-dir /path/to/SSC-FILES/TEXTBOOKS

  # Option B: Download only the 11 needed PDFs from your GitHub repo into ./capsule1_books
  python3 build_capsule1_pdf.py --download --repo ihjas-ahammed/SSC-FILES

Requires: pip install pypdf
"""

import argparse
import json
import os
import urllib.parse
import urllib.request
from pypdf import PdfReader, PdfWriter

# Exact Capsule 1 (Level 1.0) page cutouts ordered by Subject (L -> W -> T)
CAPSULE_1_SECTIONS = [
    {
        "subject": "Programming, Data Structures & Algorithms",
        "book_label": "Data Structures and Algorithms in Python - Goodrich, Tamassia, Goldwasser",
        "match_substring": "Data Structures and Algorithms in Python",
        "pages": [(24, 53), (56, 58), (61, 66), (68, 69), (71, 71)],
    },
    {
        "subject": "General Aptitude",
        "book_label": "Word Power Made Easy - Norman Lewis",
        "match_substring": "Word Power Made Easy",
        "pages": [(57, 60)],
    },
    {
        "subject": "General Aptitude",
        "book_label": "Quantitative Aptitude for Competitive Examinations - Dinesh Khattar",
        "match_substring": "Quantitative Aptitude for Competitive Examinations",
        "pages": [(20, 25), (48, 49), (132, 132), (134, 134), (244, 244), (422, 422), (446, 446)],
    },
    {
        "subject": "General Aptitude",
        "book_label": "A Modern Approach to Verbal & Non-Verbal Reasoning - R.S. Aggarwal",
        "match_substring": "Verbal",
        "match_author": "Aggarwal",
        "pages": [(22, 26)],
    },
    {
        "subject": "Calculus & Optimization",
        "book_label": "Thomas' Calculus (14th Edition) - Hass, Heil, Weir",
        "match_substring": "Thomas Calculus",
        "pages": [(20, 30), (33, 37), (40, 46)],
    },
    {
        "subject": "Probability & Statistics",
        "book_label": "Introduction to Probability and Statistics for Engineers and Scientists - Sheldon M. Ross",
        "match_substring": "Engineers and Scientists",
        "pages": [(27, 31), (34, 41), (45, 47), (50, 50), (54, 54)],
    },
    {
        "subject": "Probability & Statistics",
        "book_label": "Mathematical Statistics and Data Analysis (3rd Ed.) - John A. Rice",
        "match_substring": "Mathematical Statistics and Data Analysis",
        "pages": [(395, 402), (407, 407), (410, 416)],
    },
    {
        "subject": "Machine Learning",
        "book_label": "Machine Learning - Tom M. Mitchell",
        "match_substring": "Machine Learning (Tom M. Mitchell)",
        "pages": [(14, 27), (29, 30)],
    },
    {
        "subject": "Database Management & Warehousing",
        "book_label": "Database System Concepts (4th Ed.) - Silberschatz, Korth, Sudarshan",
        "match_substring": "Database System Concepts",
        "pages": [(15, 31)],
    },
    {
        "subject": "Linear Algebra",
        "book_label": "Introduction to Linear Algebra (4th Ed.) - Gilbert Strang",
        "match_substring": "Introduction to Linear Algebra",
        "pages": [(13, 18), (22, 31), (33, 39)],
    },
    {
        "subject": "Artificial Intelligence",
        "book_label": "Artificial Intelligence: A Modern Approach (4th Ed.) - Russell, Norvig",
        "match_substring": "Artificial Intelligence A Modern Approach",
        "pages": [(14, 40), (45, 47)],
    },
]


def matches_section(filename: str, sec: dict) -> bool:
    low = filename.lower()
    if not low.endswith(".pdf"):
        return False
    if sec["match_substring"].lower() not in low:
        return False
    if "match_author" in sec and sec["match_author"].lower() not in low:
        return False
    return True


def download_needed_books(repo: str, out_dir: str) -> None:
    os.makedirs(out_dir, exist_ok=True)
    api_url = f"https://api.github.com/repos/{repo}/contents/TEXTBOOKS"
    req = urllib.request.Request(api_url, headers={"User-Agent": "capsule-builder/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        entries = json.loads(r.read().decode("utf-8"))

    for sec in CAPSULE_1_SECTIONS:
        match = next((e for e in entries if matches_section(e["name"], sec)), None)
        if not match:
            print(f"[WARN] Could not find file in repo for: {sec['book_label']}")
            continue
        dest = os.path.join(out_dir, match["name"])
        if os.path.exists(dest) and os.path.getsize(dest) > 50_000:
            print(f"[CACHED] {match['name']}")
            continue
        q = urllib.parse.quote(match["name"])
        url = f"https://media.githubusercontent.com/media/{repo}/main/TEXTBOOKS/{q}"
        print(f"[DOWNLOADING] {match['name']} ...")
        urllib.request.urlretrieve(url, dest)


def build_merged_pdf(books_dir: str, output_pdf: str) -> None:
    files = os.listdir(books_dir)
    writer = PdfWriter()
    total_added = 0

    for sec in CAPSULE_1_SECTIONS:
        fname = next((f for f in files if matches_section(f, sec)), None)
        if not fname:
            print(f"[MISSING] {sec['book_label']}")
            continue

        pdf_path = os.path.join(books_dir, fname)
        reader = PdfReader(pdf_path)
        n_pages = len(reader.pages)
        start_out_page = len(writer.pages)
        added_here = 0

        for p_start, p_end in sec["pages"]:
            for p_num in range(p_start, p_end + 1):
                idx = p_num - 1  # 1-indexed PDF page -> 0-indexed
                if 0 <= idx < n_pages:
                    writer.add_page(reader.pages[idx])
                    added_here += 1

        if added_here > 0:
            writer.add_outline_item(f"{sec['subject']} — {sec['book_label']}", start_out_page)
            total_added += added_here
            print(f"[OK] {sec['subject']}: added {added_here} pages from {fname}")

    with open(output_pdf, "wb") as f:
        writer.write(f)
    print(f"\nMerged PDF saved to {output_pdf} ({total_added} pages total).")


def main() -> None:
    ap = argparse.ArgumentParser(description="Build Capsule 1 (L1.0) merged textbook cutouts PDF.")
    ap.add_argument("--books-dir", default="./capsule1_books", help="Directory containing the textbook PDFs")
    ap.add_argument("--download", action="store_true", help="Download only the 11 needed PDFs from GitHub first")
    ap.add_argument("--repo", default="ihjas-ahammed/SSC-FILES", help="GitHub owner/repo")
    ap.add_argument("--output", default="Capsule_1_L1.0_Cutouts.pdf", help="Output merged PDF filename")
    args = ap.parse_args()

    if args.download:
        download_needed_books(args.repo, args.books_dir)
    build_merged_pdf(args.books_dir, args.output)


if __name__ == "__main__":
    main()
