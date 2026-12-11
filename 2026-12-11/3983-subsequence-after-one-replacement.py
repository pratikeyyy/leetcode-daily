# Subsequence After One Replacement
# https://leetcode.com/problems/subsequence-after-one-replacement/
# Submission: https://leetcode.com/submissions/detail/2214375410/
# Result: Accepted 1000/1000, 237 ms, 27.7 MB
# Date: 2026-12-11 | Medium
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False
        INF = m + 1
        # pref[i]: index in t just after greedily matching s[:i]
        pref = [INF] * (n + 1)
        pref[0] = 0
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j >= m:
                break
            j += 1
            pref[i + 1] = j
        if pref[n] <= m:
            return True
        # suff[i]: index in t where greedily matching s[i:] from the end starts
        suff = [-1] * (n + 1)
        suff[n] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suff[i] = j
            j -= 1
        # Replace s[i] with any letter: it can consume any one t character
        # strictly between the matched prefix and the matched suffix.
        for i in range(n):
            if pref[i] < suff[i + 1]:
                return True
        return False
