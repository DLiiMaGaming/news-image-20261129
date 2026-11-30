# 29 November 2026 — the world's news in one image (v2)

A newspaper front page summing up Sunday 29 November 2026: the date in
large type, six stories in a grid, and six more in the ticker strip.

## The six stories

- **Spain** — the People's Party wins the snap election (134 seats);
  with Vox, the right bloc wins a majority in Congress.
- **Israel** — Netanyahu offers rival Eisenkot the first turn as prime
  minister; the two meet for two hours in Tel Aviv (deadline 6 Dec).
- **Myanmar** — an airstrike hits a wedding in Moe Bye: at least 21
  killed, five of them children; strikes across the country kill 30.
- **Taiwan** — the ruling DPP makes big gains in the local vote;
  the KMT keeps Taipei as Chiang wins a second term.
- **California** — a magnitude 5.0 quake off Manhattan Beach, the
  biggest near Los Angeles since 2014; 100+ aftershocks.
- **Economy** — Black Friday online sales hit a record $13.1 billion
  in the U.S., up 11% on last year.

Ticker: the Kunar school blast (10 killed, 110 hurt), two MSF aid
workers killed in Gaza, a Houthi missile at Riyadh intercepted,
France in recession, the ITLOS ruling on the Falklands oil bid, and
the Peru helicopter crash (8 dead). All as reported on 29 Nov 2026.

## How it is built

`draw.py` renders the page with Pillow (local only) into `entry.png`
(1024x1024, deterministic: the same bytes on every run). `main.py` is
the graded program: standard library only, it copies the shipped
`entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` byte for byte, after
checking it is a whole PNG under the 1 MiB cap.

Render it yourself:

```sh
python3 draw.py
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see LICENSE.
