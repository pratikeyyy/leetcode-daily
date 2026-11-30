# 26. Remove Duplicates from Sorted Array (Easy)
# https://leetcode.com/problems/remove-duplicates-from-sorted-array/
# Result: Accepted 362/362, 1 ms | Submission: https://leetcode.com/submissions/detail/2206170203/ | Date: 2026-11-30
from typing import List


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if not nums:
            return 0
        write = 1
        for read in range(1, len(nums)):
            if nums[read] != nums[read - 1]:
                nums[write] = nums[read]
                write += 1
        return write
