class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        r=[]
        for i in edges:
            for j in i:
                r.append(j)
        for i in r:
            if r.count(i)>=2:
                return i

        
        
        