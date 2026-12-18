# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        self.max_depth = 0
        path = []

        def dfs(node):
            if node is None:
                return
            path.append(node.val)

            if node.left is None and node.right is None:
                self.max_depth = max(self.max_depth, len(path))
            
            dfs(node.left)
            dfs(node.right)

            path.pop()
        dfs(root)

        return self.max_depth


        