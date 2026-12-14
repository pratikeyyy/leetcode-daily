# 150. Evaluate Reverse Polish Notation
# https://leetcode.com/problems/evaluate-reverse-polish-notation/
# Difficulty: Medium | Date: 2026-12-14
# Result: Accepted 24/24, 1 ms, 20.5 MB
# Submission: https://leetcode.com/submissions/detail/2216534067/ (re-submit 2216534373 also Accepted)

from typing import List


class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack: List[int] = []
        for tok in tokens:
            if tok in ("+", "-", "*", "/"):
                b = stack.pop()
                a = stack.pop()
                if tok == "+":
                    stack.append(a + b)
                elif tok == "-":
                    stack.append(a - b)
                elif tok == "*":
                    stack.append(a * b)
                else:
                    # Division truncates toward zero (unlike Python //).
                    stack.append(int(a / b))
            else:
                stack.append(int(tok))
        return stack[0]


if __name__ == "__main__":
    sol = Solution()
    # LeetCode samples
    assert sol.evalRPN(["2", "1", "+", "3", "*"]) == 9
    assert sol.evalRPN(["4", "13", "5", "/", "+"]) == 6
    assert sol.evalRPN(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]) == 22
    # Division truncates toward zero for negatives
    assert sol.evalRPN(["-7", "2", "/"]) == -3
    assert sol.evalRPN(["7", "-2", "/"]) == -3
    print("All local tests passed.")
