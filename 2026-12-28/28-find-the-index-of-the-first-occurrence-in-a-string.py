# 28. Find the Index of the First Occurrence in a String
# https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/
# Difficulty: Easy | Date: 2026-12-26 (extra problem; classic
#   sequence, next after 27)
# Result: Accepted 88/88, 2 ms on 2026-12-28 (queued from 26 Dec). Solved 97.
# Submission: https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/submissions/2226197066/
#
# Idea: KMP — build the prefix function for needle, then scan haystack
# once, falling back through the prefix links on mismatch instead of
# restarting. O(n + m).

class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if not needle:
            return 0
        # Prefix function: pi[i] = length of longest proper prefix of
        # needle[:i+1] that is also a suffix of it.
        pi = [0] * len(needle)
        j = 0
        for i in range(1, len(needle)):
            while j > 0 and needle[i] != needle[j]:
                j = pi[j - 1]
            if needle[i] == needle[j]:
                j += 1
            pi[i] = j
        j = 0
        for i, ch in enumerate(haystack):
            while j > 0 and ch != needle[j]:
                j = pi[j - 1]
            if ch == needle[j]:
                j += 1
            if j == len(needle):
                return i - len(needle) + 1
        return -1
