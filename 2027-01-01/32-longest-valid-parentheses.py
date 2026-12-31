# 32. Longest Valid Parentheses
# https://leetcode.com/problems/longest-valid-parentheses/
# Difficulty: Hard | Date: 2026-12-31 (extra problem; classic sequence, next after 31)
# Result: Accepted 237/237, 12 ms on 2027-01-01 (queued from 31 Dec)
# Submission: https://leetcode.com/problems/longest-valid-parentheses/submissions/2229104111/
#
# Idea: stack of indices with a -1 sentinel base. Push '(' indices; on
# ')' pop, and if the stack empties push the current index as the new
# base, else the valid length ending here is i - stack[-1]. O(n).

class Solution:
    def longestValidParentheses(self, s: str) -> int:
        stack = [-1]
        best = 0
        for i, ch in enumerate(s):
            if ch == "(":
                stack.append(i)
            else:
                stack.pop()
                if not stack:
                    stack.append(i)
                else:
                    best = max(best, i - stack[-1])
        return best
