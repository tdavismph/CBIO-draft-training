#!/usr/bin/env python3
"""python3 qa/keys_near.py <source file>   For each item whose correct answer is still the longest option, print the correct answer and the longest wrong answer."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_keys as K
for i in K.items(sys.argv[1]):
    if not K.longest(i) or K.longest(i, 1.25): continue
    key = [t for ok, t in i["opts"] if ok][0]; d = max((t for ok, t in i["opts"] if not ok), key=len)
    print("K(%d) %s\nD(%d) %s" % (len(key), key[:110], len(d), d))
