# 278. First Bad Version
# https://leetcode.com/problems/first-bad-version/
# Difficulty: Easy | Date: 2027-01-01 (Daily Challenge)
# Result: Accepted 24/24, 44 ms, submitted 2027-01-02 IST. https://leetcode.com/problems/first-bad-version/submissions/2229787987/ Solved 106. Cap 1/1 (1/day rule).
#
# Idea: versions are good...good bad...bad, so binary search for the
# first bad one, minimizing isBadVersion calls. O(log n).

# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:


class Solution:
    def firstBadVersion(self, n: int) -> int:
        lo, hi = 1, n
        while lo < hi:
            mid = (lo + hi) // 2
            if isBadVersion(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
