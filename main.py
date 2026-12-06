"""Best One Line of Python entry.

Writes one line of Python to /output/entry.txt: a cron next-run calculator
that parses lists, ranges and steps in all five fields, applies the
day-of-month/day-of-week OR rule, and prints the next fire time.
"""

import os
import sys

ENTRY = (
    "from datetime import*;P=lambda s,a,b:{x for p in s.split(',')if(q:=(p.replace('*',f'{a}-{b}')+'/').split('/'))if(r:=q[0].split('-'))for x in range(int(r[0]),int(r[-1])+1,int(q[1]or 1))};E='0 9 * * 1-5'.split();m,h,d,M,w=map(P,E,[0,0,1,1,0],[59,23,31,12,7]);w={(x+6)%7 for x in w};R='*'not in(E[2],E[4]);t=datetime(2026,12,7);print(next(u for i in range(10**7)if(u:=t+timedelta(0,60*i)).minute in m and u.hour in h and u.month in M and(A:=u.day in d,B:=u.weekday()in w)and(A and B or R&(A or B))))"
)


def main() -> int:
    if not ENTRY.strip() or len(ENTRY) > 500:
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        return 1
    try:
        compile(ENTRY, "<entry>", "exec")
    except SyntaxError:
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
