#!/usr/bin/env python3
"""Turn marks CSV into result cards with percentage and grade."""
import csv,sys
def grade(p): return 'A+' if p>=80 else 'A' if p>=70 else 'B' if p>=60 else 'C' if p>=50 else 'D' if p>=40 else 'F'
def main(inp):
    for r in csv.DictReader(open(inp,encoding='utf-8-sig')):
        obtained=float(r['obtained']); total=float(r['total']); p=obtained/total*100
        print(f"{r['name']}: {obtained:g}/{total:g} = {p:.1f}% Grade {grade(p)}")
if __name__=='__main__': main(sys.argv[1])
