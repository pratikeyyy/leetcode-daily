# 319. Bulb Switcher
# https://leetcode.com/problems/bulb-switcher/
# Difficulty: Medium | Date: 2026-12-24 (Daily Challenge)
# Result: Accepted 35/35 on 2026-12-26, 0 ms (queued from 24 Dec,
#   2/day cap). Solved count 93 with 25. Attempts: 1/6.
# Submission: https://leetcode.com/problems/bulb-switcher/submissions/2224800159/
#
# Idea: bulb i is toggled once per divisor of i, so it ends ON iff i
# has an odd number of divisors, i.e. iff i is a perfect square.
# Answer = count of perfect squares <= n = floor(sqrt(n)).

import math


class Solution:
    def bulbSwitch(self, n: int) -> int:
        return math.isqrt(n)
