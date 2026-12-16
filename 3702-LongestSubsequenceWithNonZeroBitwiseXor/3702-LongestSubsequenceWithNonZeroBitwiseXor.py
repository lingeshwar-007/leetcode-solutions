# Last updated: 12/16/2026, 11:30:25 AM
class Solution:
    def longestSubsequence(self, nums: list[int]) -> int:
        ans=nz=0
        for n in nums:
            nz|=n>0
            ans^=n
        return nz*(len(nums)-(not ans))