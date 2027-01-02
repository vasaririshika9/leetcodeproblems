class Solution:
    def secondHighest(self, s1: str) -> int:
        f,s=float('-inf'),float('-inf')
        for i in s1:
            if i.isdigit():
                if int(i)>f:
                    s=f
                    f=int(i) 
                elif int(i)>s and int(i)!=f:
                    s=int(i) 
        if s==float('-inf'):
            return -1 
        else:
            return s