# Last updated: 12/16/2026, 11:29:26 AM
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n=len(s)
        m=len(t)
        if n>m:
            return False
        left=[-1]*n
        right=[-1]*n
        j=0
        for i in range(n):
            while j<m and s[i]!=t[j]:
                j+=1
            if j==m:
                break
            left[i]=j
            j+=1
        j=m-1
        for i in range(n-1,-1,-1):
            while j>=0 and s[i]!=t[j]:
                j-=1
            if j<0:
                break
            right[i]=j
            j-=1
        if left[n-1]!=-1:
            return True
        for i in range(n):
            l=left[i-1] if i>0 else -1
            r=right[i+1] if i<n-1 else m
            if (i==0 or l!=-1) and (i==n-1 or r!=-1):
                if l+1<r:
                    return True
        return False