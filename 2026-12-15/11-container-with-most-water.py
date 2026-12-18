# 11. Container With Most Water
# https://leetcode.com/problems/container-with-most-water/
# Difficulty: Medium | Date: 2026-12-15 (extra problem)
# Result: Accepted on 2026-12-17 (submitted via laptop Chrome).
# Submission: (ID not recorded)

class Solution:
    def maxArea(self, height: list[int]) -> int:
        # Two pointers: the area is width * min(left height, right height).
        # Moving the shorter side inward is the only move that can ever
        # increase the area, because the width only shrinks.
        left, right = 0, len(height) - 1
        best = 0
        while left < right:
            width = right - left
            if height[left] < height[right]:
                best = max(best, width * height[left])
                left += 1
            else:
                best = max(best, width * height[right])
                right -= 1
        return best
