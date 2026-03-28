#!/usr/bin/env python3
"""Zipf's Law — rank-frequency analysis of text."""
import sys, re, collections, math
def analyze(text, top=20):
    words=re.findall(r"[a-zA-Z]+",text.lower())
    freq=collections.Counter(words); total=len(words)
    ranked=freq.most_common(top)
    print(f"  {'Rank':>4} {'Word':>12} {'Count':>7} {'Freq%':>7} {'Expected':>9} {'Ratio':>6}")
    f1=ranked[0][1] if ranked else 1
    for rank,(word,count) in enumerate(ranked,1):
        expected=f1/rank; ratio=count/expected if expected else 0
        print(f"  {rank:>4} {word:>12} {count:>7} {count/total*100:>6.2f}% {expected:>8.1f} {ratio:>6.2f}")
    return ranked
def cli():
    if len(sys.argv)>1 and sys.argv[1]=="--file":
        with open(sys.argv[2]) as f: text=f.read()
    else:
        text="the the the the a a a is is to to and but in of for it on at by an this that with from or as be was are were been have has had do does did will would shall should may might can could"*10
    analyze(text)
if __name__=="__main__": cli()
