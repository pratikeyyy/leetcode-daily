# 1202. Smallest String With Swaps (Medium)
# https://leetcode.com/problems/smallest-string-with-swaps/
# Submission: https://leetcode.com/submissions/detail/2207591866/
# Result: Accepted 36/36, 100 ms, 45.9 MB (re-submit 2207591959 also Accepted)
# Date: 2026-12-02
#
# Union-Find over indices connected by pairs; within each component,
# place its characters in sorted order at its sorted indices.
from typing import List

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb

        for a, b in pairs:
            union(a, b)

        from collections import defaultdict
        groups = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(i)

        res = list(s)
        for idxs in groups.values():
            chars = sorted(s[i] for i in idxs)
            for i, ch in zip(sorted(idxs), chars):
                res[i] = ch
        return "".join(res)
