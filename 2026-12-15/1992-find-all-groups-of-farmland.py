# 1992. Find All Groups of Farmland
# https://leetcode.com/problems/find-all-groups-of-farmland/
# Difficulty: Medium | Date: 2026-12-15 (Daily Challenge)
# Result: Accepted on 2026-12-17 (submitted via laptop Chrome).
# Submission: (ID not recorded)

class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        groups = []
        for i in range(m):
            for j in range(n):
                # A farmland cell is a group's top-left corner when there is
                # no farmland directly above it or to its left. Groups are
                # rectangular and never 4-directionally adjacent, so every
                # group has exactly one such corner.
                if land[i][j] == 1 and (i == 0 or land[i - 1][j] == 0) \
                        and (j == 0 or land[i][j - 1] == 0):
                    r2 = i
                    while r2 + 1 < m and land[r2 + 1][j] == 1:
                        r2 += 1
                    c2 = j
                    while c2 + 1 < n and land[i][c2 + 1] == 1:
                        c2 += 1
                    groups.append([i, j, r2, c2])
        return groups
