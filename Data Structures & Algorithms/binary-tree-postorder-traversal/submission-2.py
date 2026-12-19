# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        if root is None:
            return []

        stack = [root]
        stack1 = []

        while stack:
            node = stack.pop()
            stack1.append(node)

            if node.left:
                stack.append(node.left)
            
            if node.right:
                stack.append(node.right)

        result = []

        while stack1:
            result.append(stack1.pop().val)

        return result      