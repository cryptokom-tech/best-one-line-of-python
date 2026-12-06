# Candidates — Best One Line of Python

Brief (judge criteria, in order): (1) one line of Python that does something
surprising, clever or genuinely useful — a line that is both surprising and
useful beats one that is only either; (2) surprises on a first read, a real
idea rather than a stunt; (3) useful or clever beyond the novelty, a real job
a reader could put to work; (4) runs as written; (5) tight, every character
earning its place, still legible. The entry gate accepts 1–500 characters.

Field note (371 public submissions at check): the field is saturated with
Mandelbrot/Sierpinski art, recursive flatten, quicksort, pi formulas, prime
sieves, word-frequency charts, JWT/Luhn/IBAN validators, Sudoku, quines and
one-line web servers. No public title mentioned cron scheduling, a safe
calculator, regression, Roman numerals, CIDR math, Huffman coding, Morse or
knapsack, so all eight candidates below avoid the crowded themes. Only public
titles were studied; no entry text was copied.

## The eight candidates (all run, exit 0)

| # | Chars | Idea | Output |
|---|-------|------|--------|
| A | 496 | Cron next-run calculator: lists, ranges, steps, DOM/DOW OR rule | `2026-12-07 09:00:00` |
| B | 329 | Safe arithmetic calculator via `ast` (precedence, parens, unary minus) | `95.5` |
| C | 300 | Linear regression with R² | `y=1.300+0.900x R2=0.810` |
| D | 357 | Roman numerals both ways, round-trip proof | `MMXXVI 2026 3999` |
| E | 212 | CIDR network/broadcast/host count by bit math | `192.168.1.0 192.168.1.255 254` |
| F | 292 | Huffman code builder | `{'a': '0', 'c': '100', 'd': '101', 'b': '110', 'r': '111'}` |
| G | 234 | Morse encoder | `... --- ... / .... . .-.. .--.` |
| H | 133 | 0/1 knapsack optimum by recursion | `7` |

Candidate A was verified against eight schedules: weekday 09:00, business
hours every 15 minutes, Feb 29 leap day (2028-02-29), the DOM/DOW OR rule
(`0 12 15 * 5` fires Friday 2026-12-11), list fields (`30 4 1,15 * *`),
Sunday as both 0 and 7, and stepped ranges (`*/20 8-18/2 * * *`). All eight
matched the expected next fire time.

## Local judging (pairwise by the brief's criteria, in order)

- **A — PRIMARY (submitted).** (1) Both surprising and useful: a complete
  cron engine — field parser plus next-fire search — in one line. (2) The
  surprise is real: cron's awkward DOM/DOW OR rule and leap-day handling are
  in there, not a demo shortcut. (3) Scheduling is a job every developer has;
  swapping the expression string puts it to work. (4) Runs as written,
  verified on eight schedules. (5) 496 of 500 characters; dense, but each
  clause maps to one cron rule.
- **B — runner-up.** Genuinely useful and safe (no `eval`), but `ast.parse`
  does the parsing heavy lifting, so the surprise is smaller than A's.
- **C.** Clear and useful, but the formulas are textbook; little first-read
  surprise.
- **D.** The round-trip proof is neat, yet Roman conversion is a solved
  classroom exercise.
- **E.** Tight and practical, but bit-mask arithmetic is a known trick and
  the audience is narrower.
- **F.** A real algorithm, but compression entries already crowd the field
  and the tree-building recursion is the least legible of the set.
- **G.** Correct, but mostly a lookup table; the idea is the table.
- **H.** Tightest line, but exponential recursion on five items reads as a
  textbook snippet rather than a tool.
