#!/usr/bin/env python3
"""Count-Min Sketch for frequency estimation."""
import hashlib, sys

class CountMinSketch:
    def __init__(self, width=1000, depth=5):
        self.w = width; self.d = depth
        self.table = [[0]*width for _ in range(depth)]
    def _hash(self, item, i):
        return int(hashlib.sha256(f"{i}:{item}".encode()).hexdigest(), 16) % self.w
    def add(self, item, count=1):
        for i in range(self.d): self.table[i][self._hash(item, i)] += count
    def estimate(self, item):
        return min(self.table[i][self._hash(item, i)] for i in range(self.d))

if __name__ == "__main__":
    cms = CountMinSketch()
    words = sys.argv[1:] or "the cat sat on the mat the cat".split()
    for w in words: cms.add(w)
    for w in sorted(set(words)): print(f"{w}: ~{cms.estimate(w)}")
