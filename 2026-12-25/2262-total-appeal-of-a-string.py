# 2262. Total Appeal of A String
# https://leetcode.com/problems/total-appeal-of-a-string/
# Difficulty: Hard | Date: 2026-12-23 (Daily Challenge)
# Result: Accepted 77/77 on 2026-12-25, 97 ms (queued from 23 Dec,
#   2/day cap). Solved count 91 with 23. Attempts: 1/6.
# Submission: https://leetcode.com/problems/total-appeal-of-a-string/submissions/2224233164/
#
# Idea: cur = appeal sum of all substrings ending at i. When s[i] was
# last seen at prev, it adds 1 to the distinct count of substrings
# starting after prev, i.e. (i - prev) substrings ending at i.

class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        cur = 0
        ans = 0
        for i, ch in enumerate(s):
            cur += i - last.get(ch, -1)
            ans += cur
            last[ch] = i
        return ans
