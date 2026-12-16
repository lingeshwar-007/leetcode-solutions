# Last updated: 12/16/2026, 11:38:28 AM
class Solution:
    def maximumProduct(self, nums: List[int]) -> int:
        nums.sort()
        return max(nums[-1] * nums[-2] * nums[-3],nums[0] * nums[1] * nums[-1])