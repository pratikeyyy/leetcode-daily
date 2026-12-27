# 672. Bulb Switcher II
# https://leetcode.com/problems/bulb-switcher-ii/
# Difficulty: Medium | Date: 2026-12-25 (Daily Challenge)
# Result: Accepted 80/80 on 2026-12-27, 8 ms (queued from 25 Dec,
#   2/day cap). Solved count 95 with 27. Attempts: 1/6.
# Submission: https://leetcode.com/problems/bulb-switcher-ii/submissions/2225441331/
#
# Idea: the 4 button patterns repeat every 6 bulbs, so the status of
# the first min(n, 6) bulbs determines the whole row. DP over the set
# of reachable bitmasks, one press at a time (<= 64 states).

class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        k = min(n, 6)
        buttons = []
        for kind in range(4):
            mask = 0
            for i in range(k):
                bulb = i + 1  # 1-indexed
                if (
                    kind == 0
                    or (kind == 1 and bulb % 2 == 0)
                    or (kind == 2 and bulb % 2 == 1)
                    or (kind == 3 and (bulb - 1) % 3 == 0)
                ):
                    mask |= 1 << i
            buttons.append(mask)
        states = {(1 << k) - 1}  # all on
        for _ in range(presses):
            states = {s ^ b for s in states for b in buttons}
        return len(states)
