# 16. 3Sum Closest
# https://leetcode.com/problems/3sum-closest/
# Difficulty: Medium | Date: 2026-12-17 (extra problem)
# Result: Accepted 110/110 on 2026-12-19 (backlog; cloud browser direct
#   login as pratikey). Solved count 78 -> 80.
# Submission: https://leetcode.com/submissions/detail/2220209004/

class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()
        n = len(nums)
        best = nums[0] + nums[1] + nums[2]
        for i in range(n - 2):
            lo, hi = i + 1, n - 1
            while lo < hi:
                total = nums[i] + nums[lo] + nums[hi]
                if abs(total - target) < abs(best - target):
                    best = total
                if total < target:
                    lo += 1
                elif total > target:
                    hi -= 1
                else:
                    return total
        return best
