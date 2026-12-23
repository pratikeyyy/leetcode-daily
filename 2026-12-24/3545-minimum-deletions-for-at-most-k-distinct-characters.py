# 3545. Minimum Deletions for At Most K Distinct Characters
# https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/
# Difficulty: Easy | Date: 2026-12-22 (Daily Challenge)
# Result: Accepted 936/936 on 2026-12-24 (submitted twice; queued
#   from 22 Dec, 2/day cap). Solved count 89 with 24.
# Submission: https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/submissions/2223581314/
#   (first Accepted submission 2223581285)
# Attempts: 1/6 blocked retry 24 Dec 01:59 IST (API auth_failed,
#   Turnstile) before the Accepted submissions ~02:00 IST.
#
# Idea: count frequencies; if distinct <= k, 0 deletions. Else delete
# all occurrences of the (distinct-k) least frequent characters.

from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = sorted(Counter(s).values())
        excess = len(freq) - k
        return sum(freq[:excess]) if excess > 0 else 0
