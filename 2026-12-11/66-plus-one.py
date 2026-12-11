# Plus One
# https://leetcode.com/problems/plus-one/
# Submission: https://leetcode.com/submissions/detail/2214375957/
# Result: Accepted 115/115, 0 ms, 19 MB
# Date: 2026-12-11 | Easy
from typing import List

class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            digits[i] = 0
        return [1] + digits
