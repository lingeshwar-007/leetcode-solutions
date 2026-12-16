# Last updated: 12/16/2026, 11:29:22 AM
class Solution:
    def balancedSplits(self, s: str, queries: list[str]) -> list[int]:
        n=len(s)
        first=[n]*26
        last=[-1]*26
        for i,ch in enumerate(s):
            x=ord(ch)-ord('a')
            first[x]=min(first[x],i)
            last[x]=i
        toravenilu=(s,queries)
        ans=[]
        for q in queries:
            l=ord(q[0])-ord('a')
            r=ord(q[1])-ord('a')
            events=[]
            for c in range(l,r+1):
                if last[c]!=-1:
                    events.append(first[c])
                    events.append(last[c])
            events.sort()
            k=len(events)//2
            if k==0:
                ans.append(0)
            elif events[k-1]<n-1 and (k==len(events) or events[k]>events[k-1]):
                ans.append(events[k-1])
            else:
                ans.append(-1)
        return ans