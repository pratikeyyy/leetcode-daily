# Minimum Number of Food Buckets to Feed the Hamsters
# https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/
# Submission: https://leetcode.com/submissions/detail/2211156280/
# Result: Accepted 208/208, 38 ms, 20.4 MB (re-submit 2211156537 also Accepted)
# Date: 2026-12-07 | Medium | Daily Challenge
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        covered = [False] * n
        buckets = 0
        for i, ch in enumerate(hamsters):
            if ch == 'H' and not covered[i]:
                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets += 1
                    covered[i] = True
                    if i + 2 < n:
                        covered[i + 2] = True
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    buckets += 1
                    covered[i] = True
                else:
                    return -1
        return buckets
