# Last updated: 12/16/2026, 11:30:21 AM
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        first = second = 0
        for x in nums:
            v = abs(x)
            if v > first:
                second = first
                first = v
            elif v > second:
                second = v
        return first * second * 100000