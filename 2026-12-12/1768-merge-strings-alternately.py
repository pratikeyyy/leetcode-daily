# Merge Strings Alternately
# https://leetcode.com/problems/merge-strings-alternately/
# Submission: https://leetcode.com/submissions/detail/2215109115/
# Result: Accepted 108/108, 45 ms, 19 MB
# Date: 2026-12-12 | Easy
class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        res = []
        for i in range(max(len(word1), len(word2))):
            if i < len(word1):
                res.append(word1[i])
            if i < len(word2):
                res.append(word2[i])
        return "".join(res)
