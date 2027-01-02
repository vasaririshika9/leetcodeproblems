class Solution:
    def maxProfit(self, p: list[int]) -> int:
        b=p[0]
        k=0
        for i in range(1,len(p)):
            if p[i]<b:
                b=p[i]
            elif p[i]-k>=b:
                k=p[i]-b 
        return k
        