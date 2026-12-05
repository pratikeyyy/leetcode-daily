# Counting Bits
# https://leetcode.com/problems/counting-bits/
# Submission: https://leetcode.com/submissions/detail/2209696857/
# Result: Accepted 15/15, 4 ms, 20.3 MB (re-submit 2209697751 also Accepted)
# Date: 2026-12-05 | Easy | Extra (daily 3561 Cloudflare-blocked)
class Solution:
    def countBits(self, n: int) -> list[int]:
        ans = [0] * (n + 1)
        for i in range(1, n + 1):
            ans[i] = ans[i >> 1] + (i & 1)
        return ans


# Local tests
sol = Solution()
assert sol.countBits(2) == [0, 1, 1]
assert sol.countBits(5) == [0, 1, 1, 2, 1, 2]
assert sol.countBits(0) == [0]
print("all tests passed")
