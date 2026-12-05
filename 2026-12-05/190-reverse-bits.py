# Reverse Bits
# https://leetcode.com/problems/reverse-bits/
# Submission: https://leetcode.com/submissions/detail/2209852162/
# Result: Accepted 600/600, 0 ms, 19.2 MB
# Date: 2026-12-05 | Easy | Replacement for 3561 (skipped after 6 Cloudflare-blocked attempts)
class Solution:
    def reverseBits(self, n: int) -> int:
        result = 0
        for _ in range(32):
            result = (result << 1) | (n & 1)
            n >>= 1
        return result


# Local tests
sol = Solution()
assert sol.reverseBits(43261596) == 964176192
assert sol.reverseBits(2147483644) == 1073741822
assert sol.reverseBits(0) == 0
assert sol.reverseBits(1) == 2147483648
print("all tests passed")
