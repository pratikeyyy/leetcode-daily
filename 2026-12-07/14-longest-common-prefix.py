# Longest Common Prefix
# https://leetcode.com/problems/longest-common-prefix/
# Submission: https://leetcode.com/submissions/detail/2211156721/
# Result: Accepted 126/126, 0 ms, 19.3 MB (re-submit 2211156889 also Accepted)
# Date: 2026-12-07 | Easy | Extra (curated list)
class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""
        prefix = strs[0]
        for s in strs[1:]:
            while not s.startswith(prefix):
                prefix = prefix[:-1]
                if not prefix:
                    return ""
        return prefix
