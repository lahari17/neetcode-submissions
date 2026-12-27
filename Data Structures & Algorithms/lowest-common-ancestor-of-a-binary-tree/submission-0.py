# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':

        def find_path(node, target, path):
            if not node:
                return False

            path.append(node)

            if node is target:
                return True

            if(find_path(node.left, target, path) or find_path(node.right, target, path)):
                return True
            
            path.pop()
            return False

        path_p = []
        path_q = []

        find_path(root, p, path_p)
        find_path(root, q, path_q)

        lca = None

        plen = min(len(path_p), len(path_q))
        for i in range(plen):
            if path_p[i] is path_q[i]:
                lca = path_p[i]
            else:
                break
        return lca