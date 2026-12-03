# 100. Same Tree (Easy)
# https://leetcode.com/problems/same-tree/
# Submission: https://leetcode.com/submissions/detail/2208326466/
# Result: Accepted 68/68, 0 ms, 19.3 MB (re-submit 2208326628 also Accepted)
# Date: 2026-12-03 | Extra (sprint)
from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            return True
        if not p or not q:
            return False
        return (p.val == q.val
                and self.isSameTree(p.left, q.left)
                and self.isSameTree(p.right, q.right))


if __name__ == "__main__":
    s = Solution()
    a = TreeNode(1, TreeNode(2), TreeNode(3))
    b = TreeNode(1, TreeNode(2), TreeNode(3))
    c = TreeNode(1, TreeNode(2))
    d = TreeNode(1, None, TreeNode(2))
    print(s.isSameTree(a, b))  # True
    print(s.isSameTree(c, d))  # False
    print(s.isSameTree(None, None))  # True
