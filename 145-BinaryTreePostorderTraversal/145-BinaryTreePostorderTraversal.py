# Last updated: 12/16/2026, 11:40:28 AM
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorder(self,ans,root):
        if root:
            self.postorder(ans,root.left)
            self.postorder(ans,root.right)
            ans.append(root.val)
        return ans
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        ans=[]
        return self.postorder(ans,root)
        