# 17. Letter Combinations of a Phone Number
# https://leetcode.com/problems/letter-combinations-of-a-phone-number/
# Difficulty: Medium | Date: 2026-12-19 (extra problem; curated list
#   exhausted, next classic in sequence after 11/15/16/18)
# Result: Accepted on 2026-12-21 ~16:43 IST (submitted twice; backlog,
#   solved locally 2026-12-19, queued for 21 Dec). Solved count 83.
#   Daily 1961 SKIPPED 21 Dec after 6/6 blocked attempts, never retry.
# Submission: https://leetcode.com/problems/letter-combinations-of-a-phone-number/submissions/2221803372/
#   (second Accepted submission 2221803581)
# Attempts: 3/6 blocked retries 21 Dec (API auth_failed, Turnstile)
#   before the Accepted submissions above.

class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        if not digits:
            return []
        mapping = {
            "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
            "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz",
        }
        res = [""]
        for d in digits:
            res = [prefix + ch for prefix in res for ch in mapping[d]]
        return res
