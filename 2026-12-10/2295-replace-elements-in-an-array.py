# Replace Elements in an Array
# https://leetcode.com/problems/replace-elements-in-an-array/
# Submission: https://leetcode.com/submissions/detail/2213589410/
# Result: Accepted 80/80, 61 ms, 67.7 MB
# Date: 2026-12-10 | Medium
from typing import List

class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        pos = {v: i for i, v in enumerate(nums)}
        for old, new in operations:
            i = pos.pop(old)
            nums[i] = new
            pos[new] = i
        return nums
