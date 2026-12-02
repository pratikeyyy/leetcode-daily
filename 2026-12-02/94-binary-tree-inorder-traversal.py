# 94. Binary Tree Inorder Traversal (Easy)
# https://leetcode.com/problems/binary-tree-inorder-traversal/
# Submission: https://leetcode.com/submissions/detail/2207592034/
# Result: Accepted 71/71, 0 ms, 19.3 MB (re-submit 2207592173 also Accepted)
# Date: 2026-12-02
#
# Iterative inorder traversal with an explicit stack: go left as far as
# possible, visit, then go right.
from typing import List, Optional

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        res, stack, cur = [], [], root
        while stack or cur:
            while cur:
                stack.append(cur)
                cur = cur.left
            cur = stack.pop()
            res.append(cur.val)
            cur = cur.right
        return res
