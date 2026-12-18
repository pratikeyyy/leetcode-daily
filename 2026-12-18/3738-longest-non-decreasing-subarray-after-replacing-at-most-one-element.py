# 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element
# https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/
# Difficulty: Medium | Date: 2026-12-16 (Daily Challenge)
# Result: Accepted 579/579, 506 ms on 2026-12-18 (cloud browser direct login);
#   re-submit Accepted 499 ms. Solved count 76 -> 78.
# Submission: https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/submissions/2219560555/

class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # left[i]: length of the non-decreasing run ending at i.
        # right[i]: length of the non-decreasing run starting at i.
        left = [1] * n
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                left[i] = left[i - 1] + 1
        right = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        # No replacement at all.
        best = max(left)

        # Try every index k as the replaced element. Extending to the
        # full non-decreasing run on a side is always at least as good.
        # Both sides can be taken together only if a value fits between
        # nums[k - 1] and nums[k + 1]; otherwise take the better side.
        for k in range(n):
            left_len = left[k - 1] if k > 0 else 0
            right_len = right[k + 1] if k < n - 1 else 0
            if k == 0 or k == n - 1 or nums[k - 1] <= nums[k + 1]:
                best = max(best, left_len + 1 + right_len)
            else:
                best = max(best, left_len + 1, 1 + right_len)
        return min(best, n)
