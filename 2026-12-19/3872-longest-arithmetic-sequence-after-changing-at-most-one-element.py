# 3872. Longest Arithmetic Sequence After Changing At Most One Element
# https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/
# Difficulty: Medium | Date: 2026-12-17 (Daily Challenge)
# Result: Accepted 911/911 on 2026-12-19 (backlog; cloud browser direct
#   login as pratikey). Solved count 78 -> 80.
# Submission: https://leetcode.com/submissions/detail/2220208438/

class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 3:
            return n
        diffs = [nums[i + 1] - nums[i] for i in range(n - 1)]
        m = len(diffs)

        # left[i]: length of the equal-difference run ending at i.
        # right[i]: length of the equal-difference run starting at i.
        left = [1] * m
        for i in range(1, m):
            if diffs[i] == diffs[i - 1]:
                left[i] = left[i - 1] + 1
        right = [1] * m
        for i in range(m - 2, -1, -1):
            if diffs[i] == diffs[i + 1]:
                right[i] = right[i + 1] + 1

        # Best existing arithmetic run, extended by one changed element
        # at either end (that end difference becomes whatever we want).
        ans = min(n, max(left) + 2)

        # Change an interior element p: its two neighbouring differences
        # diffs[p-1] and diffs[p] must both become the common difference D,
        # so diffs[p-1] + diffs[p] == 2 * D. Runs on either side join in
        # only when their difference already equals D.
        for p in range(1, n - 1):
            total = diffs[p - 1] + diffs[p]
            if total % 2 != 0:
                continue
            d = total // 2
            length = 2  # the two repaired differences
            if p - 2 >= 0 and diffs[p - 2] == d:
                length += left[p - 2]
            if p + 1 < m and diffs[p + 1] == d:
                length += right[p + 1]
            ans = max(ans, length + 1)  # differences -> elements

        return min(ans, n)
