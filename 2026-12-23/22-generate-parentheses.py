# 22. Generate Parentheses
# https://leetcode.com/problems/generate-parentheses/
# Difficulty: Medium | Date: 2026-12-21 (extra problem; curated list
#   exhausted, next classic in sequence after 19)
# Result: NOT SUBMITTED yet — queued (oldest queued first, 2/day cap;
#   21 Dec submissions are 1961 + 17, 22 Dec queue 2104 + 19).
#   Queued for 23 Dec 2026. Tested locally vs samples + Catalan counts.
# Submission: (filled after submission)


class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res = []

        def backtrack(cur: str, opened: int, closed: int) -> None:
            if len(cur) == 2 * n:
                res.append(cur)
                return
            if opened < n:
                backtrack(cur + "(", opened + 1, closed)
            if closed < opened:
                backtrack(cur + ")", opened, closed + 1)

        backtrack("", 0, 0)
        return res
