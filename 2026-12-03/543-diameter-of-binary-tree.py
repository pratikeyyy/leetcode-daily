# 543. Diameter of Binary Tree (Easy)
# https://leetcode.com/problems/diameter-of-binary-tree/
# Submission: https://leetcode.com/submissions/detail/2208493516/
# Result: Accepted 106/106, 5 ms, 21.9 MB
# Date: 2026-12-03 | Replacement for 1203 (skipped after 6 Cloudflare-blocked attempts)
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.best = 0

        def depth(node):
            if not node:
                return 0
            left = depth(node.left)
            right = depth(node.right)
            # Path through this node uses left + right edges
            self.best = max(self.best, left + right)
            return 1 + max(left, right)

        depth(root)
        return self.best


if __name__ == "__main__":
    def build(vals):
        if not vals:
            return None
        nodes = [None if v is None else TreeNode(v) for v in vals]
        kids = nodes[::-1]
        root = kids.pop()
        for node in nodes:
            if node:
                if kids:
                    node.left = kids.pop()
                if kids:
                    node.right = kids.pop()
        return root

    s = Solution()
    # LeetCode samples: [1,2,3,4,5] -> 3 ; [1,2] -> 1
    assert s.diameterOfBinaryTree(build([1, 2, 3, 4, 5])) == 3
    assert s.diameterOfBinaryTree(build([1, 2])) == 1
    assert s.diameterOfBinaryTree(build([1])) == 0
    assert s.diameterOfBinaryTree(None) == 0
    print("All local tests passed")
