# 739. Daily Temperatures (Medium)
# https://leetcode.com/problems/daily-temperatures/
# Result: Accepted — https://leetcode.com/submissions/detail/2216375288/ (48/48, 89 ms, 27.8 MB)
# Attempts: 1
from typing import List

class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        answer = [0] * n
        stack = []  # indices with decreasing temperatures
        for i, t in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < t:
                j = stack.pop()
                answer[j] = i - j
            stack.append(i)
        return answer
