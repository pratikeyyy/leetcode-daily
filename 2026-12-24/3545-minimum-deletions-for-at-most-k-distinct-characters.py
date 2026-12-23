# 3545. Minimum Deletions for At Most K Distinct Characters
# https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/
# Difficulty: Easy | Date: 2026-12-22 (Daily Challenge)
# Result: NOT SUBMITTED yet — queued behind 2104 + 19 (22 Dec) and
#   2060 + 22 (23 Dec), oldest queued first, max 2/day. Queued for 24 Dec 2026.
# Submission: (filled after submission)
# Attempts: 1/6 (24 Dec 2026 retry: API auth_failed, cloud Turnstile-blocked, not submitted)
#
# Idea: count frequencies; if distinct <= k, 0 deletions. Else delete
# all occurrences of the (distinct-k) least frequent characters.

from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = sorted(Counter(s).values())
        excess = len(freq) - k
        return sum(freq[:excess]) if excess > 0 else 0
