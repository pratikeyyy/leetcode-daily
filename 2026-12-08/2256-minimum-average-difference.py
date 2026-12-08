# Minimum Average Difference
# https://leetcode.com/problems/minimum-average-difference/
# Submission: https://leetcode.com/submissions/detail/2211952492/
# Result: Accepted 78/78, 125 ms, 29.5 MB (re-submit 2211952705 also Accepted)
# Date: 2026-12-08 | Medium | Daily Challenge
from typing import List

class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)
        prefix = 0
        best_idx = 0
        best_diff = None
        for i, x in enumerate(nums):
            prefix += x
            left_avg = prefix // (i + 1)
            right_avg = 0 if i == n - 1 else (total - prefix) // (n - i - 1)
            diff = abs(left_avg - right_avg)
            if best_diff is None or diff < best_diff:
                best_diff = diff
                best_idx = i
        return best_idx
