class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        r=[]
        for i in arr:
            if arr.count(i)==1 :
                if i not in r :
                    r.append(i)
        if len(r)<k:
            return ""
        else:
            return r[k-1]
        