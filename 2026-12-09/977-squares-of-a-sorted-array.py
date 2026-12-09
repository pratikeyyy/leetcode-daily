# Squares of a Sorted Array
# https://leetcode.com/problems/squares-of-a-sorted-array/
# Submission: https://leetcode.com/submissions/detail/2212797543/
# Result: Accepted 137/137, 10 ms, 21.2 MB
# Date: 2026-12-09 | Easy
from typing import List

class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0] * n
        left, right = 0, n - 1
        for i in range(n - 1, -1, -1):
            if abs(nums[left]) > abs(nums[right]):
                res[i] = nums[left] * nums[left]
                left += 1
            else:
                res[i] = nums[right] * nums[right]
                right -= 1
        return res
