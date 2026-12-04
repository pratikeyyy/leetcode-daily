# First Matching Character From Both Ends
# https://leetcode.com/problems/first-matching-character-from-both-ends/
# Submission: https://leetcode.com/submissions/detail/2209026614/
# Result: Accepted 673/673, 0 ms, 19.1 MB (re-submit 2209026696 also Accepted)
# Date: 2026-12-04 | Daily Challenge | Easy
class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        for i in range(n):
            if s[i] == s[n - 1 - i]:
                return i
        return -1


# Local tests
sol = Solution()
assert sol.firstMatchingIndex("abcacbd") == 1
assert sol.firstMatchingIndex("abc") == 1
assert sol.firstMatchingIndex("abcdab") == -1
assert sol.firstMatchingIndex("a") == 0
assert sol.firstMatchingIndex("ab") == -1
assert sol.firstMatchingIndex("aa") == 0
print("all tests passed")
