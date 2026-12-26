# Thermo Rush
Open `index.html` in a browser. It works offline. To host it, put `index.html` (and the PDF next to it, for the download link) on any static host.
Progress is stored in the browser under the key `thermoRush.phy6cj304.m1.v1`; keep that key and the concept ids unchanged when you edit content.

Rebuild: `cd source && python3 make.py` (needs Python and Node). `--pdf` also rebuilds the PDF (needs pdflatex and rsvg-convert).
