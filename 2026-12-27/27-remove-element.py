# 27. Remove Element
# https://leetcode.com/problems/remove-element/
# Difficulty: Easy | Date: 2026-12-25 (extra problem; classic
#   sequence, 26 already solved 30 Nov)
# Result: Accepted 116/116 on 2026-12-27, 0 ms (queued from 25 Dec,
#   2/day cap). Solved count 95 with 672. Attempts: 1/6.
# Submission: https://leetcode.com/problems/remove-element/submissions/2225441486/
#
# Idea: two pointers — write index keeps only values != val.

from typing import List


class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        write = 0
        for x in nums:
            if x != val:
                nums[write] = x
                write += 1
        return write
