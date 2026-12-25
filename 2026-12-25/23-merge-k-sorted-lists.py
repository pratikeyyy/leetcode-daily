# 23. Merge k Sorted Lists
# https://leetcode.com/problems/merge-k-sorted-lists/
# Difficulty: Hard | Date: 2026-12-23 (extra problem; classic
#   sequence, missing between 22 and 24)
# Result: Accepted 135/135 on 2026-12-25, 9 ms (queued from 23 Dec,
#   2/day cap). Solved count 91 with 2262. Attempts: 1/6.
# Submission: https://leetcode.com/problems/merge-k-sorted-lists/submissions/2224233319/

# Definition for singly-linked list (provided by LeetCode).
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

import heapq


class Solution:
    def mergeKLists(self, lists):
        heap = []
        for idx, node in enumerate(lists):
            if node:
                heapq.heappush(heap, (node.val, idx, node))
        dummy = None
        tail = None
        while heap:
            val, idx, node = heapq.heappop(heap)
            if dummy is None:
                # Reuse first node class for dummy via a fresh node
                dummy = type(node)(0)
                tail = dummy
            tail.next = node
            tail = node
            if node.next:
                heapq.heappush(heap, (node.next.val, idx, node.next))
        if dummy is None:
            return None
        tail.next = None
        return dummy.next
