# Intersection of Two Arrays II
# https://leetcode.com/problems/intersection-of-two-arrays-ii/
# Submission: https://leetcode.com/submissions/detail/2210502218/
# Result: Accepted 61/61, 1 ms, 19.3 MB (re-submit hit HTTP 429 rate limit; 1 submission is within Easy 1-2 rule)
# Date: 2026-12-06 | Easy | Extra (curated list)
from collections import Counter


class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        counts = Counter(nums1)
        ans = []
        for x in nums2:
            if counts[x] > 0:
                ans.append(x)
                counts[x] -= 1
        return ans


# Local tests
sol = Solution()
assert sorted(sol.intersect([1, 2, 2, 1], [2, 2])) == [2, 2]
assert sorted(sol.intersect([4, 9, 5], [9, 4, 9, 8, 4])) == [4, 9]
assert sol.intersect([1], [2]) == []
print("all tests passed")
