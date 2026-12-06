# Valid Arrangement of Pairs
# https://leetcode.com/problems/valid-arrangement-of-pairs/
# Submission: https://leetcode.com/submissions/detail/2210501837/
# Result: Accepted 41/41, 409 ms, 85.4 MB (re-submits 2210501957, 2210502079 also Accepted)
# Date: 2026-12-06 | Hard | Daily Challenge
from collections import defaultdict


class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        out_deg = defaultdict(int)
        in_deg = defaultdict(int)
        for u, v in pairs:
            graph[u].append(v)
            out_deg[u] += 1
            in_deg[v] += 1

        start = pairs[0][0]
        for node in out_deg:
            if out_deg[node] - in_deg[node] == 1:
                start = node
                break

        # Iterative Hierholzer for the Eulerian path
        stack = [start]
        path = []
        while stack:
            node = stack[-1]
            if graph[node]:
                stack.append(graph[node].pop())
            else:
                path.append(stack.pop())
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]


# Local tests
sol = Solution()
for pairs in (
    [[5, 1], [4, 5], [11, 9], [9, 4]],
    [[1, 3], [3, 2], [2, 1]],
    [[1, 2], [1, 3], [2, 1]],
    [[1, 2]],
):
    ans = sol.validArrangement([p[:] for p in pairs])
    assert sorted(map(tuple, ans)) == sorted(map(tuple, pairs)), (pairs, ans)
    assert all(ans[i][1] == ans[i + 1][0] for i in range(len(ans) - 1)), ans
print("all tests passed")
