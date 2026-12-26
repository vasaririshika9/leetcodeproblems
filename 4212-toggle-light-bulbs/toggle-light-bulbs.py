class Solution:
    def toggleLightBulbs(self, b: list[int]) -> list[int]:
        r=[]
        for i in b:
            c=b.count(i)
            if c%2==1:
                r.append(i)
        r=list(set(r))

        return sorted(r)