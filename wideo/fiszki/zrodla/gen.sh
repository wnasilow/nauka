#!/bin/bash
# $1 topic $2 ep $3 terms
t=$1; e=$2; terms=$3
ctx=$(cat /mnt/dane/podcast_kodeki/scripts/ep$e.txt)
[ "$t" = h264 ] && ctx="$ctx
$(sed -n '130,200p;324,362p;398,430p' /mnt/dane/ksiazka_h264/streszczenie_H264.md)"
claude -p --model haiku --output-format text "You write study flashcards for a programmer learning video/audio coding. Use the podcast script below as the main source (stay consistent with it), plus general knowledge where the script is thin. Be accurate.

Terms (one card each, in this order, keep the term text exactly as given as the 'term' field):
$terms

Return ONLY a JSON array, no prose, no code fences. Each element:
{\"term\": \"...\", \"full\": \"full expansion of the acronym, or empty string if the term is not an acronym\", \"exp\": \"1-2 short plain-English sentences, max 35 words, concrete (numbers where useful)\", \"pl\": \"short Polish hint, max 8 words, proper Polish technical term (e.g. 'próbkowanie chrominancji 4:2:0', 'klatka kluczowa')\"}

SCRIPT:
$ctx" > out_$t.json 2> err_$t.txt
