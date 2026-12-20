# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def height(node):
            if node is None:
                return 0
            
            return 1 + max(height(node.left), height(node.right))

        def diameter(node):
            if node is None:
                return 0
            
            through_node = (height(node.left) + height(node.right))
            left_diameter = diameter(node.left)
            right_diameter = diameter(node.right)
            return max(through_node, left_diameter, right_diameter)

        return diameter(root)
        