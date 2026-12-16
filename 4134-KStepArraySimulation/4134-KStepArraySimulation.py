# Last updated: 12/16/2026, 11:29:06 AM
class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        for _ in range(k):
            up=nums.copy()
            for i in range(len(nums)):
                if i>0 and nums[i]>nums[i-1]:
                    up[i]+=1
                if i<len(nums)-1 and nums[i]<=nums[i+1]:
                    up[i]-=1
            nums=up
        return nums