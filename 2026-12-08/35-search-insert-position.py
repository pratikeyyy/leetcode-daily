# Search Insert Position
# https://leetcode.com/problems/search-insert-position/
# Submission: https://leetcode.com/submissions/detail/2211952869/
# Result: Accepted 68/68, 0 ms, 19.9 MB (re-submit 2211953031 also Accepted)
# Date: 2026-12-08 | Easy
from typing import List
from bisect import bisect_left

class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        return bisect_left(nums, target)
