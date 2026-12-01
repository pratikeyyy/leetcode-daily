# 1201. Ugly Number III (Medium)
# https://leetcode.com/problems/ugly-number-iii/
# Submission: https://leetcode.com/submissions/detail/2206857712/
# Result: Accepted 53/53, 0 ms, 19.4 MB (re-submit 2206857788 also Accepted)
# Date: 2026-12-01
#
# Count numbers <= x divisible by a, b or c via inclusion-exclusion,
# then binary-search the smallest x whose count reaches n.

from math import gcd


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def lcm(x: int, y: int) -> int:
            return x // gcd(x, y) * y

        ab, bc, ac = lcm(a, b), lcm(b, c), lcm(a, c)
        abc = lcm(ab, c)

        def count(x: int) -> int:
            return (
                x // a + x // b + x // c
                - x // ab - x // bc - x // ac
                + x // abc
            )

        lo, hi = 1, 2 * 10 ** 9
        while lo < hi:
            mid = (lo + hi) // 2
            if count(mid) >= n:
                hi = mid
            else:
                lo = mid + 1
        return lo


if __name__ == "__main__":
    s = Solution()
    # n=3, a=2, b=3, c=5 -> ugly numbers: 2,3,4,5,6,8,9,10 -> 3rd is 4
    assert s.nthUglyNumber(3, 2, 3, 5) == 4
    # n=4, a=2, b=3, c=4 -> 2,3,4,6 -> 4th is 6
    assert s.nthUglyNumber(4, 2, 3, 4) == 6
    # n=5, a=2, b=11, c=13 -> 2,4,6,8,10 -> 5th is 10
    assert s.nthUglyNumber(5, 2, 11, 13) == 10
    # n=1, a=2, b=3, c=5 -> 2
    assert s.nthUglyNumber(1, 2, 3, 5) == 2
    print("All local tests passed")
