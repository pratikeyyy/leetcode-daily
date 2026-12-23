# 24. Swap Nodes in Pairs
# https://leetcode.com/problems/swap-nodes-in-pairs/
# Difficulty: Medium | Date: 2026-12-22 (extra problem; next classic
#   in sequence after 19/22)
# Result: Accepted 55/55 on 2026-12-24 (submitted twice; queued
#   from 22 Dec, 2/day cap). Solved count 89 with 3545.
# Submission: https://leetcode.com/problems/swap-nodes-in-pairs/submissions/2223581542/
#   (first Accepted submission 2223581508)

# Definition for singly-linked list (provided by LeetCode).
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def swapPairs(self, head):
        dummy = type(head)(0, head) if head else None
        if not head:
            return None
        prev = dummy
        while prev.next and prev.next.next:
            a = prev.next
            b = a.next
            a.next = b.next
            b.next = a
            prev.next = b
            prev = a
        return dummy.next
