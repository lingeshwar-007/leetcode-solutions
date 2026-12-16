# Last updated: 12/16/2026, 11:29:20 AM
class Solution:
    def rearrangeArray(self, nums: list[int], k: int) -> list[int]:
        nums.sort()
        tot=sum(nums)
        if tot==k:
            return []
        pre=[0]
        for i in nums:
            pre.append(pre[-1]+i)
        for j in range(len(nums)):
            tar1=pre[j]+k
            pos1=bisect_left(pre,tar1,j+1,len(nums)+1)
            if pos1<=len(nums) and pre[pos1]==tar1:
                continue
            tar2=pre[j]+k-tot
            pos2=bisect_left(pre,tar2,0,j+1)
            if pos2<=j and pre[pos2]==tar2:
                continue
            return nums[j:]+nums[:j]
        return []