# 15. 3Sum
# https://leetcode.com/problems/3sum/
# Difficulty: Medium | Date: 2026-12-16 (extra problem)
# Result: Accepted 314/314, 583 ms on 2026-12-18 (cloud browser direct login);
#   re-submit Accepted 601 ms. Solved count 76 -> 78.
# Submission: https://leetcode.com/problems/3sum/submissions/2219560892/

class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        n = len(nums)
        result = []
        for i in range(n - 2):
            if nums[i] > 0:
                break
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            lo, hi = i + 1, n - 1
            while lo < hi:
                total = nums[i] + nums[lo] + nums[hi]
                if total < 0:
                    lo += 1
                elif total > 0:
                    hi -= 1
                else:
                    result.append([nums[i], nums[lo], nums[hi]])
                    lo += 1
                    hi -= 1
                    while lo < hi and nums[lo] == nums[lo - 1]:
                        lo += 1
                    while lo < hi and nums[hi] == nums[hi + 1]:
                        hi -= 1
        return result
