# Last updated: 12/16/2026, 11:39:41 AM
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def binaryTreePaths(self, root):
        result = []
        def dfs(node, path):
            if not node:
                return
            path += str(node.val)
            if not node.left and not node.right:
                result.append(path)
                return
            path += "->"
            dfs(node.left, path)
            dfs(node.right, path)
        dfs(root, "")
        return result