# Last updated: 12/16/2026, 11:33:50 AM
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def averageOfSubtree(self, root: TreeNode) -> int:
        ans=0
        def dfs(node):
            nonlocal ans
            if node is None:
                return 0,0
            lsum,lcount=dfs(node.left)
            rsum,rcount=dfs(node.right)
            tsum=lsum+rsum+node.val
            tcount=lcount+rcount+1
            if node.val==tsum//tcount:
                ans+=1
            return tsum,tcount
        dfs(root)
        return ans