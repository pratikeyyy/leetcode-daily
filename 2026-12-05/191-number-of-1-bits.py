# Number of 1 Bits
# https://leetcode.com/problems/number-of-1-bits/
# Submission: https://leetcode.com/submissions/detail/2209696082/
# Result: Accepted 598/598, 0 ms, 19.3 MB (re-submit 2209697320 also Accepted)
# Date: 2026-12-05 | Easy | Extra (sprint)
class Solution:
    def hammingWeight(self, n: int) -> int:
        return bin(n).count("1")


# Local tests
sol = Solution()
assert sol.hammingWeight(11) == 3
assert sol.hammingWeight(128) == 1
assert sol.hammingWeight(2147483645) == 30
assert sol.hammingWeight(0) == 0
print("all tests passed")
