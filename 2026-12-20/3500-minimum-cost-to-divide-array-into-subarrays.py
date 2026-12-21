# 3500. Minimum Cost to Divide Array Into Subarrays
# https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/
# Difficulty: Hard | Date: 2026-12-18 (Daily Challenge)
# Result: Accepted 759/759 on 2026-12-20 (submitted twice; backlog,
#   solved locally 2026-12-18, queued for 20 Dec). Solved count 82
#   with 18.
# Submission: https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/submissions/2220957618/
# Attempts: 6 (earlier attempts Turnstile-blocked at login; later
#   cloud-browser direct login as pratikey succeeded 20 Dec)
#
# Idea: dp[i] = min total cost for the first i elements. The k*i term
# for the t-th subarray can be rewritten: sum over subarrays of
# k * (suffix cost from that subarray's start), because each earlier
# subarray index counts once for every later segment's cost. So a
# segment (j, i] adds prefNums[i] * (prefCost[i] - prefCost[j])
# + k * (prefCost[n] - prefCost[j]). O(n^2), n <= 1000.

class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)
        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]

        INF = float("inf")
        dp = [INF] * (n + 1)
        dp[0] = 0
        total_cost = pref_cost[n]
        for i in range(1, n + 1):
            best = INF
            pn_i = pref_nums[i]
            pc_i = pref_cost[i]
            for j in range(i):
                val = dp[j] + pn_i * (pc_i - pref_cost[j]) + k * (total_cost - pref_cost[j])
                if val < best:
                    best = val
            dp[i] = best
        return dp[n]
