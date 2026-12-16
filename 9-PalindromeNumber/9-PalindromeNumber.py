# Last updated: 12/16/2026, 11:42:53 AM
class Solution:
    def isPalindrome(self, x: int) -> bool:
        m=str(x)
        if m==m[::-1]:
            f=bool(1)
        else:
            f=bool(0)
        return f
            
        