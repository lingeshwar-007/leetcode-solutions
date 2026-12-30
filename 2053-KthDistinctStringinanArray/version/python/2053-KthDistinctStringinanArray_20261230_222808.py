# Last updated: 12/30/2026, 10:28:08 PM
1class Solution:
2    def kthDistinct(self, arr, k):
3        freq={}
4        for s in arr:
5            if s in freq:
6                freq[s]+=1
7            else:
8                freq[s]=1
9        for s in arr:
10            if freq[s]==1:
11                k-=1
12                if k==0:
13                    return s
14        return ""