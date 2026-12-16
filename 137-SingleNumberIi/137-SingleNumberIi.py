# Last updated: 12/16/2026, 11:40:43 AM
class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        s=sum(nums)
        m=sum(set(nums))
        return int((m*3-s)/2)