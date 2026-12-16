# Last updated: 12/16/2026, 11:33:23 AM
class Solution:
    def maximumCount(self, nums: List[int]) -> int:
        p=n=0
        for i in nums:
            if i>0:
                p+=1
            if i<0:
                n+=1
        return max(p,n)