class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        s=""
        for i in digits:
            s+=str(i) 
        n=int(s)
        n=n+1 
        n=str(n)
        r=[]
        for i in  n:
            r.append(int(i))
        return r
        