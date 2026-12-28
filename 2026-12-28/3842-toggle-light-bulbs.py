# 3842. Toggle Light Bulbs
# https://leetcode.com/problems/toggle-light-bulbs/
# Difficulty: Easy | Date: 2026-12-26 (Daily Challenge)
# Result: Accepted 1000/1000, 1 ms on 2026-12-28 (queued from 26 Dec). Solved 97.
# Submission: https://leetcode.com/problems/toggle-light-bulbs/submissions/2226196954/
#
# Idea: a bulb ends on iff it is toggled an odd number of times.
# Keep the set of currently-on bulbs, toggling membership per element,
# then return it sorted.

from typing import List


class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        on = set()
        for b in bulbs:
            if b in on:
                on.remove(b)
            else:
                on.add(b)
        return sorted(on)
