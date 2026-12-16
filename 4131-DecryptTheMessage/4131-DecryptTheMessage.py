# Last updated: 12/16/2026, 11:29:08 AM
class Solution:
    def decryptMessage(self, s: str) -> str:
        list=s.split(" ")
        ans=""
        space=0
        for i in  list:
            if space>0:
                ans+=" "
            ind=i.index('#')
            chars=i[:ind]
            inc=int(i[ind+1:])
            for j in chars:
                ans+=chr((ord(j)-ord('a')-inc) %26+ord('a'))
            space+=1
        return ans