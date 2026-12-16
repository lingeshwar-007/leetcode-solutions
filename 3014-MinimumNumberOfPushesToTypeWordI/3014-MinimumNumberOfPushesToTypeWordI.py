# Last updated: 12/16/2026, 11:32:52 AM
class Solution:
    def minimumPushes(self, A: str) -> int:
        q,r=divmod(len(A),8)
        return ((q<<2)+r)*(q+1)