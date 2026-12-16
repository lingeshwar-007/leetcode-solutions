# Last updated: 12/16/2026, 11:30:34 AM
class Solution:
    def gcdOfOddEvenSums(self, n: int) -> int:
        so=n**2
        se=n*(n+1)
        return math.gcd(so,se)