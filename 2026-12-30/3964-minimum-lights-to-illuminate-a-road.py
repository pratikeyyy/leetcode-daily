# 3964. Minimum Lights to Illuminate a Road
# https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/
# Difficulty: Medium | Date: 2026-12-28 (Daily Challenge)
# Result: Accepted 999/999, 266 ms on 2026-12-30 (queued from 28 Dec)
# Submission: https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/submissions/2227710833/
#
# Idea: difference array marks every position lit by a working bulb.
# Each maximal dark gap of length L needs ceil(L / 3) extra bulbs,
# since one extra bulb lights itself plus both neighbours (3 in a row)
# and placing them greedily from the gap's left edge achieves that bound.

from typing import List


class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                lo = max(0, i - v)
                hi = min(n - 1, i + v)
                diff[lo] += 1
                diff[hi + 1] -= 1
        ans = 0
        cover = 0
        gap = 0
        for i in range(n):
            cover += diff[i]
            if cover > 0:
                ans += (gap + 2) // 3
                gap = 0
            else:
                gap += 1
        ans += (gap + 2) // 3
        return ans
