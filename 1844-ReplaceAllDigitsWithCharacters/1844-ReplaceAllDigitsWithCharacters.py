# Last updated: 12/16/2026, 11:34:58 AM
class Solution:
    def replaceDigits(self, s: str) -> str:
        chars=list(s)
        for i in range(1,len(chars),2):
            chars[i]=chr(ord(chars[i-1])+int(chars[i]))

        return "".join(chars)