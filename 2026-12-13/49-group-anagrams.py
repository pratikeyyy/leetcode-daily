# 49. Group Anagrams (Medium)
# Problem: https://leetcode.com/problems/group-anagrams/
# Submission: https://leetcode.com/submissions/detail/2215870274/
# Result: Accepted 130/130, 10 ms, 22.7 MB
# Date: 2026-12-13

from typing import List
from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for s in strs:
            groups[tuple(sorted(s))].append(s)
        return list(groups.values())
