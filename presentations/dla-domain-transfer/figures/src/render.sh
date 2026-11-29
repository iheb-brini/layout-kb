#!/bin/bash
# usage: render.sh in.svg out.png W H  -- wraps the svg in html with the Plex fonts, screenshots at 2x
in="$1"; out="$2"; w="$3"; h="$4"
tmp="$(mktemp -d)"
{ echo '<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=block"><style>html,body{margin:0;padding:0;background:#FBFBF8}svg{display:block}text{font-family:"IBM Plex Sans",Inter,sans-serif}.m{font-family:"IBM Plex Mono",monospace}</style></head><body>'; cat "$in"; echo '</body></html>'; } > "$tmp/page.html"
timeout 90 google-chrome --headless=new --disable-gpu --no-sandbox --hide-scrollbars --force-device-scale-factor=2 --virtual-time-budget=6000 --window-size=$w,$h --screenshot="$out" "file://$tmp/page.html" >/dev/null 2>&1
rm -rf "$tmp"; ls -la "$out" | awk '{print $5, $9}'
