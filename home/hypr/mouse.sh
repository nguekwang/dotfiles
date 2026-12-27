#!/bin/bash

DIRECTION="$1"
STEP=30

POS=$(hyprctl cursorpos)
X=$(echo "$POS" | cut -d ',' -f 1)
Y=$(echo "$POS" | cut -d ',' -f 2)

case "$DIRECTION" in
    w) Y=$((Y - STEP)) ;;
    s) Y=$((Y + STEP)) ;;
    a) X=$((X - STEP)) ;;
    d) X=$((X + STEP)) ;;
esac

hyprctl dispatch "hl.dsp.cursor.move({ x = $X, y = $Y })"
