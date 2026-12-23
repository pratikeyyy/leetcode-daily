# 24. Swap Nodes in Pairs
# https://leetcode.com/problems/swap-nodes-in-pairs/
# Difficulty: Medium | Date: 2026-12-22 (extra problem; next classic
#   in sequence after 19/22)
# Result: NOT SUBMITTED yet — queued behind 2104 + 19 (22 Dec) and
#   2060 + 22 (23 Dec), oldest queued first, max 2/day. Queued for 24 Dec 2026.
# Submission: (filled after submission)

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
