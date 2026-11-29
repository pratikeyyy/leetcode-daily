# Roman to Integer
# https://leetcode.com/problems/roman-to-integer/
# Result: Accepted 3999/3999, 5 ms, 19 MB
# Submission: https://leetcode.com/submissions/detail/2205550114/
# Date: 2026-11-29


class Solution:
    def romanToInt(self, s: str) -> int:
        values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
        total = 0
        prev = 0
        for ch in reversed(s):
            cur = values[ch]
            if cur < prev:
                total -= cur
            else:
                total += cur
            prev = cur
        return total


if __name__ == "__main__":
    sol = Solution()
    assert sol.romanToInt("III") == 3
    assert sol.romanToInt("LVIII") == 58
    assert sol.romanToInt("MCMXCIV") == 1994
    print("All sample tests passed")
