# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

#recursive soln
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.remaining = k
        self.answer = None

        def inorder(node):
            if not node or self.answer is not None:
                return

            if self.answer is not None:
                return

            inorder(node.left)

            self.remaining -=1

            if self.remaining == 0:
                self.answer = node.val
                return

            inorder(node.right)

        inorder(root)
        return self.answer





        