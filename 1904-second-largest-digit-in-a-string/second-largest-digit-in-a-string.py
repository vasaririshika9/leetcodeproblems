class Solution:
    def secondHighest(self, s: str) -> int:
        r=set()
        for i in s:
            if i.isdigit() :
                r.add(int(i))
        r=list(r)
        r=sorted(r)
        if len(r)>1:
            return r[-2]
        else:
            return -1
        