# 1791. Find Center of Star Graph
# https://leetcode.com/problems/find-center-of-star-graph/
# Difficulty: Easy | Date: 2026-12-31 (Daily Challenge)
# Result: Accepted 61/61, 0 ms on 2027-01-01 (queued from 31 Dec)
# Submission: https://leetcode.com/problems/find-center-of-star-graph/submissions/2229103964/
#
# Idea: the center appears in every edge, so it is the common node of
# the first two edges. O(1).

from typing import List


class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        a, b = edges[0]
        c, d = edges[1]
        return a if a in (c, d) else b
