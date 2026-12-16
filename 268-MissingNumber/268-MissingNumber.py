# Last updated: 12/16/2026, 11:39:36 AM
class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)

        exp= n * (n + 1) // 2
        act= sum(nums)

        return exp- act