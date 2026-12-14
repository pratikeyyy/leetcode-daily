# 155. Min Stack
# https://leetcode.com/problems/min-stack/
# Difficulty: Medium | Date: 2026-12-14
# Result: Accepted 46/46, 294 ms, 33.2 MB
# Submission: https://leetcode.com/submissions/detail/2216533557/ (re-submit 2216533811 also Accepted)

from typing import List


class MinStack:
    def __init__(self):
        # Each entry stores (value, minimum so far).
        self.stack: List[List[int]] = []

    def push(self, val: int) -> None:
        cur_min = val if not self.stack else min(val, self.stack[-1][1])
        self.stack.append([val, cur_min])

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][1]


if __name__ == "__main__":
    # LeetCode sample
    ms = MinStack()
    ms.push(-2)
    ms.push(0)
    ms.push(-3)
    assert ms.getMin() == -3
    ms.pop()
    assert ms.top() == 0
    assert ms.getMin() == -2
    # Extra checks: duplicates of the minimum
    ms2 = MinStack()
    ms2.push(5)
    ms2.push(5)
    ms2.push(1)
    ms2.push(1)
    assert ms2.getMin() == 1
    ms2.pop()
    assert ms2.getMin() == 1
    ms2.pop()
    assert ms2.getMin() == 5
    assert ms2.top() == 5
    print("All local tests passed.")
