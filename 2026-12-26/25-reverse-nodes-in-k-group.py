# 25. Reverse Nodes in k-Group
# https://leetcode.com/problems/reverse-nodes-in-k-group/
# Difficulty: Hard | Date: 2026-12-24 (extra problem; classic
#   sequence, missing between 24 and 26)
# Result: Accepted 62/62 on 2026-12-26, 1 ms (queued from 24 Dec,
#   2/day cap). Solved count 93 with 319. Attempts: 1/6.
# Submission: https://leetcode.com/problems/reverse-nodes-in-k-group/submissions/2224800304/
#
# Idea: walk group by group. First check k nodes exist ahead; if not,
# leave the tail as-is. Otherwise reverse those k nodes in place and
# stitch the previous group's tail to the new group head.

# Definition for singly-linked list (provided by LeetCode).
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def reverseKGroup(self, head, k):
        if head is None or k == 1:
            return head
        dummy = type(head)(0)
        dummy.next = head
        group_prev = dummy
        while True:
            # Find the k-th node from group_prev.
            kth = group_prev
            for _ in range(k):
                kth = kth.next
                if kth is None:
                    return dummy.next
            group_next = kth.next
            # Reverse nodes group_prev.next .. kth.
            prev = group_next
            cur = group_prev.next
            while cur is not group_next:
                nxt = cur.next
                cur.next = prev
                prev = cur
                cur = nxt
            new_tail = group_prev.next
            group_prev.next = kth
            group_prev = new_tail
