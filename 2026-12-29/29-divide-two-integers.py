# 29. Divide Two Integers
# https://leetcode.com/problems/divide-two-integers/
# Difficulty: Medium | Date: 2026-12-27 (extra problem; classic
#   sequence, next after 28)
# Result: Accepted 994/994, 0 ms on 2026-12-29 (queued from 27 Dec)
# Submission: https://leetcode.com/problems/divide-two-integers/submissions/2226949773/
#
# Idea: work with absolute values and subtract the largest shifted
# multiple of the divisor each round (binary long division), so no
# multiplication/division/mod. Clamp the one overflow case
# (-2^31 / -1) to 2^31 - 1. O(log^2 n).


class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        if dividend == -(2**31) and divisor == -1:
            return 2**31 - 1
        negative = (dividend < 0) != (divisor < 0)
        a, b = abs(dividend), abs(divisor)
        quotient = 0
        while a >= b:
            shift = 0
            while a >= (b << (shift + 1)):
                shift += 1
            quotient += 1 << shift
            a -= b << shift
        return -quotient if negative else quotient
