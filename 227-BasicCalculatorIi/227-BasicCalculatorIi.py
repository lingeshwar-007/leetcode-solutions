# Last updated: 12/16/2026, 11:39:54 AM
class Solution:
    def calculate(self, s: str) -> int:
        ans=""
        for i in s:
            ans+=i
            if i=='/':
                ans+='/'
        return int(eval(ans))