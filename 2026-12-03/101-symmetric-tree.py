# 101. Symmetric Tree (Easy)
# https://leetcode.com/problems/symmetric-tree/
# Submission: https://leetcode.com/submissions/detail/2208326712/
# Result: Accepted 201/201, 1 ms, 19.5 MB (re-submit 2208326783 also Accepted)
# Date: 2026-12-03 | Extra (sprint, 2nd extra - daily blocked)
from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        def mirror(a, b):
            if not a and not b:
                return True
            if not a or not b:
                return False
            return (a.val == b.val
                    and mirror(a.left, b.right)
                    and mirror(a.right, b.left))
        return mirror(root, root) if root else True


if __name__ == "__main__":
    s = Solution()
    t1 = TreeNode(1, TreeNode(2, TreeNode(3), TreeNode(4)), TreeNode(2, TreeNode(4), TreeNode(3)))
    t2 = TreeNode(1, TreeNode(2, None, TreeNode(3)), TreeNode(2, None, TreeNode(3)))
    print(s.isSymmetric(t1))  # True
    print(s.isSymmetric(t2))  # False
    print(s.isSymmetric(None))  # True
