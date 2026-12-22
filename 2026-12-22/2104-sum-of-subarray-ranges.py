# 2104. Sum of Subarray Ranges
# https://leetcode.com/problems/sum-of-subarray-ranges/
# Difficulty: Medium | Date: 2026-12-20 (Daily Challenge)
# Result: Accepted 22 Dec 2026 (submitted twice)
# Submission: 2222217478
# Attempts: 4/6 (22 Dec 01:59 + 03:59 + 05:59 + 07:59 IST retries Turnstile-blocked, not submitted)
#
# Idea: sum of (max - min) over all subarrays = (sum of subarray
# maximums) - (sum of subarray minimums). Each computed in O(n)
# with a monotonic stack counting how many subarrays each element
# is the max/min of (strict on one side to avoid double counting).

class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        def total(is_max: bool) -> int:
            n = len(nums)
            left = [0] * n
            stack: list[int] = []
            for i, x in enumerate(nums):
                while stack and ((nums[stack[-1]] <= x) if is_max else (nums[stack[-1]] >= x)):
                    stack.pop()
                left[i] = i - (stack[-1] if stack else -1)
                stack.append(i)
            right = [0] * n
            stack = []
            for i in range(n - 1, -1, -1):
                x = nums[i]
                while stack and ((nums[stack[-1]] < x) if is_max else (nums[stack[-1]] > x)):
                    stack.pop()
                right[i] = (stack[-1] if stack else n) - i
                stack.append(i)
            return sum(nums[i] * left[i] * right[i] for i in range(n))

        return total(True) - total(False)
