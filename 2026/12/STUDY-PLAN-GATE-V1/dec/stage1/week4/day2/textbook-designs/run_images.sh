#!/usr/bin/env bash
# Make every sheet with Codex GPT Image, all in parallel. Usage: ./run_images.sh [name ...]
cd "$(dirname "$(readlink -f "$0")")"
names=("$@"); [ ${#names[@]} -gt 0 ] || names=(cover web-phone web-desktop cues-1 cues-2 cues-3 cues-4 teach-A teach-B)
for n in "${names[@]}"; do
  codex exec -m gpt-6.1-terra -c model_reasoning_effort="low" --skip-git-repo-check -s workspace-write -C "$PWD" - < "p_$n.txt" > "log_$n.txt" 2>&1 &
done
wait
for n in "${names[@]}"; do [ -f "$n.png" ] && echo "ok $n" || echo "MISSING $n"; done
