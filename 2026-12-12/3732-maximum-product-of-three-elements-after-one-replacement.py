# Maximum Product of Three Elements After One Replacement
# https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/
# Submission: https://leetcode.com/submissions/detail/2215108899/
# Result: Accepted 821/821, 36 ms, 31.6 MB
# Date: 2026-12-12 | Medium
from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # Keep the two elements with largest absolute value; replace a third
        # element with +10^5 or -10^5 to match the pair's sign.
        mx = mx2 = 0
        for x in nums:
            v = abs(x)
            if v > mx:
                mx, mx2 = v, mx
            elif v > mx2:
                mx2 = v
        return mx * mx2 * 100000
