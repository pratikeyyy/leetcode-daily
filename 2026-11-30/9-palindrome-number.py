# 9. Palindrome Number (Easy)
# https://leetcode.com/problems/palindrome-number/
# Result: Accepted 11515/11515, 12 ms | Submission: https://leetcode.com/submissions/detail/2206169366/ | Date: 2026-11-30
class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        s = str(x)
        return s == s[::-1]
