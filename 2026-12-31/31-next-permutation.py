# 31. Next Permutation
# https://leetcode.com/problems/next-permutation/
# Difficulty: Medium | Date: 2026-12-29 (extra problem; classic
#   sequence, next after 30)
# Result: Accepted 268/268, 0 ms on 2026-12-31 (queued from 29 Dec)
# Submission: https://leetcode.com/problems/next-permutation/submissions/2228451697/
#
# Idea: scan from the right for the first index i where nums[i] <
# nums[i+1] (the pivot). If none, the array is descending, so reverse
# it to the smallest permutation. Otherwise swap the pivot with the
# smallest element to its right that is greater than it, then reverse
# the suffix after i to make it ascending. O(n), in place.

from typing import List


class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        n = len(nums)
        i = n - 2
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1
        if i >= 0:
            j = n - 1
            while nums[j] <= nums[i]:
                j -= 1
            nums[i], nums[j] = nums[j], nums[i]
        lo, hi = i + 1, n - 1
        while lo < hi:
            nums[lo], nums[hi] = nums[hi], nums[lo]
            lo += 1
            hi -= 1
