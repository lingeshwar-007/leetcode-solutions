# Last updated: 12/16/2026, 11:31:33 AM
class Solution:
    def smallestPalindrome(self, s: str) -> str:
        n=len(s)
        freq=Counter(s[:n>>1])
        half="".join(c*freq[c] for c in ascii_lowercase)
        mid=s[n>>1] if n&1 else ""
        return half+mid+half[::-1]