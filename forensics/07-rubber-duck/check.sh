#!/bin/bash
echo "== TYPE ==";     file "$1"
echo "== COMMENTS =="; exiftool -a "$1" | grep -i comment
echo "== STRINGS ==";  strings "$1" | grep -iE 'flag|ctf|pass'
echo "== HIDDEN ==";   binwalk "$1"
