# Last updated: 12/16/2026, 11:37:17 AM
class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        l=0
        z=0
        m=0
        a=[]
        for r in range(len(nums)):
            if nums[r]==0:
                z+=1
            if z<=k:
                m=max(m,r-l+1)
            while l<r and z>k:
                if nums[l]==0:
                    z-=1
                l+=1
            #a.append((l,r,z,m))
            #r+=1
        return m