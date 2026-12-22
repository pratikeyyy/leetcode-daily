# 2060. Check if an Original String Exists Given Two Encoded Strings
# https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/
# Difficulty: Hard | Date: 2026-12-21 (Daily Challenge)
# Result: NOT SUBMITTED yet — queued (oldest queued first, 2/day cap;
#   21 Dec submissions are 1961 + 17, 22 Dec queue 2104 + 19).
#   Queued for 23 Dec 2026. Tested locally vs samples + extra cases.
# Submission: (filled after submission)

from functools import lru_cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @lru_cache(maxsize=None)
        def dfs(i: int, j: int, diff: int) -> bool:
            # diff > 0: s1 has diff extra wildcard chars s2 must still match
            # diff < 0: s2 has -diff extra wildcard chars s1 must still match
            if i == n and j == m:
                return diff == 0
            if i < n and s1[i].isdigit():
                num = 0
                k = i
                while k < n and s1[k].isdigit() and k - i < 3:
                    num = num * 10 + int(s1[k])
                    k += 1
                    if dfs(k, j, diff + num):
                        return True
                return False
            if j < m and s2[j].isdigit():
                num = 0
                k = j
                while k < m and s2[k].isdigit() and k - j < 3:
                    num = num * 10 + int(s2[k])
                    k += 1
                    if dfs(i, k, diff - num):
                        return True
                return False
            if diff == 0:
                return i < n and j < m and s1[i] == s2[j] and dfs(i + 1, j + 1, 0)
            if diff > 0:
                return j < m and dfs(i, j + 1, diff - 1)
            return i < n and dfs(i + 1, j, diff + 1)

        return dfs(0, 0, 0)
