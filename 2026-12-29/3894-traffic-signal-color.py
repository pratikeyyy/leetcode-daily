# 3894. Traffic Signal Color
# https://leetcode.com/problems/traffic-signal-color/
# Difficulty: Easy | Date: 2026-12-27 (Daily Challenge)
# Result: Accepted 999/999, 1 ms on 2026-12-29 (queued from 27 Dec)
# Submission: https://leetcode.com/problems/traffic-signal-color/submissions/2226949615/
#
# Idea: direct conditional checks on the timer value. O(1).


class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"
        if timer == 30:
            return "Orange"
        if 30 < timer <= 90:
            return "Red"
        return "Invalid"
