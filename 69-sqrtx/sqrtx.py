class Solution:
    def mySqrt(self, x: int) -> int:
        l=0
        h=x 
        a=0
        while l<=h:
            m=(l+h)//2 
            if m*m<=x:
                l=m+1
                a=m 
            else:
                h=m-1
        return a