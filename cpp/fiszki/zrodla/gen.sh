#!/bin/bash
# $1 id  $2 typ(E/M)  $3 terms  $4 ep(dla M)
id=$1; typ=$2; terms=$3; S=/mnt/dane/robocze/fiszki_cpp/src/cpp
if [ "$typ" = E ]; then ctx=$(cat $S/concepts/$id/about.md 2>/dev/null; for d in $(grep -l "\"$id\"" $S/exercises/concept/*/.meta/config.json 2>/dev/null | xargs -r -n1 dirname | xargs -r -n1 dirname); do cat $d/.docs/introduction.md 2>/dev/null; done)
else ctx=$(for e in $4; do cat /mnt/dane/podcast_cpp/scripts/ep$e.txt; done); fi
claude -p --model haiku --output-format text "You write study flashcards for an experienced programmer learning modern C++ (C++17/20/23). Use the material below as the main source; correct it with your own knowledge where needed. Be accurate and idiomatic (prefer modern style).

Terms (one card each, in this order; copy the term text exactly into 'term'):
$terms

Write exp and code comments in English; only pl is Polish. Return ONLY a JSON array, no prose, no code fences. Each element:
{\"term\": \"...\", \"exp\": \"in ENGLISH, 1-2 plain sentences, max 35 words, no code inside\", \"code\": \"tiny C++ snippet, 1-4 lines, max 160 chars, newline as \\\\n; empty string only if truly useless\", \"pl\": \"short Polish hint, max 8 words, proper Polish term (e.g. 'referencja do stałej', 'przeciążanie funkcji')\"}

MATERIAL:
$ctx" > out_$id.json 2> err_$id.txt
