# Missing Number
# https://leetcode.com/problems/missing-number/
# Submission: https://leetcode.com/submissions/detail/2209026739/
# Result: Accepted 122/122, 0 ms, 20.2 MB (re-submit hit LeetCode HTTP 429, not retried)
# Date: 2026-12-04 | Easy | Extra (sprint)
class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        return n * (n + 1) // 2 - sum(nums)


# Local tests
sol = Solution()
assert sol.missingNumber([3, 0, 1]) == 2
assert sol.missingNumber([0, 1]) == 2
assert sol.missingNumber([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8
assert sol.missingNumber([0]) == 1
print("all tests passed")
