# Last updated: 12/16/2026, 11:31:18 AM
class Solution:
    def uniqueXorTriplets(self, nums: List[int]) -> int:
        n=len(nums)
        if n<=2:
            return n
        ans=0
        for i in nums:
            ans|=i
        return ans+1