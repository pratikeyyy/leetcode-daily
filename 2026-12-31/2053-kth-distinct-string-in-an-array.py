# 2053. Kth Distinct String in an Array
# https://leetcode.com/problems/kth-distinct-string-in-an-array/
# Difficulty: Easy | Date: 2026-12-30 (Daily Challenge)
# Result: Accepted 66/66, 0 ms on 2026-12-31 (queued from 30 Dec)
# Submission: https://leetcode.com/problems/kth-distinct-string-in-an-array/submissions/2228451257/
#
# Idea: count frequencies, then walk the array in order and return
# the k-th string whose frequency is exactly 1, else "".

from collections import Counter
from typing import List


class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        freq = Counter(arr)
        for s in arr:
            if freq[s] == 1:
                k -= 1
                if k == 0:
                    return s
        return ""
