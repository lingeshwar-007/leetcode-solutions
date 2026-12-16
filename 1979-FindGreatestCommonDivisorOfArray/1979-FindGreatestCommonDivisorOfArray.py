# Last updated: 12/16/2026, 11:34:37 AM
class Solution:
    def findGCD(self, nums: List[int]) -> int:
        mini=min(nums)
        maxi=max(nums)
        return math.gcd(mini,maxi)
        