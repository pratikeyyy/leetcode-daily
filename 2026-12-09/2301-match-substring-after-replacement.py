# Match Substring After Replacement
# https://leetcode.com/problems/match-substring-after-replacement/
# Submission: https://leetcode.com/submissions/detail/2212797457/
# Result: Accepted 117/117, 1039 ms, 35 MB (re-submits 2212797611, 2212797676 also Accepted)
# Date: 2026-12-09 | Hard | Daily Challenge
import re
from typing import List

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        allowed = {}
        for old, new in mappings:
            allowed.setdefault(old, set()).add(new)
        parts = []
        for ch in sub:
            opts = allowed.get(ch)
            if opts:
                chars = "".join(sorted(opts | {ch}))
                parts.append("[" + re.escape(chars).replace("\\-", "-") + "]")
            else:
                parts.append(re.escape(ch))
        return re.search("".join(parts), s) is not None
