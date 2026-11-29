# Process Restricted Friend Requests
# https://leetcode.com/problems/process-restricted-friend-requests/
# Result: Accepted 49/49, 1424 ms, 19.9 MB
# Submission: https://leetcode.com/submissions/detail/2205549231/
# Date: 2026-11-29

from typing import List


class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        result = []
        for u, v in requests:
            ru, rv = find(u), find(v)
            if ru == rv:
                result.append(True)
                continue
            ok = True
            for a, b in restrictions:
                ra, rb = find(a), find(b)
                if (ra == ru and rb == rv) or (ra == rv and rb == ru):
                    ok = False
                    break
            if ok:
                parent[ru] = rv
                result.append(True)
            else:
                result.append(False)
        return result


if __name__ == "__main__":
    s = Solution()
    assert s.friendRequests(3, [[0, 1]], [[0, 2], [2, 1]]) == [True, False]
    assert s.friendRequests(3, [[0, 1]], [[1, 2], [0, 2]]) == [True, False]
    assert s.friendRequests(5, [[0, 1], [1, 2], [2, 3]], [[0, 4], [1, 2], [3, 1], [3, 4]]) == [True, False, True, False]
    print("All sample tests passed")
