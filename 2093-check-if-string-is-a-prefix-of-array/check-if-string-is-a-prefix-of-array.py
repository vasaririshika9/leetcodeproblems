class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        r=[]
        t=""
        a=False
        for i in words:
            t=t+i 
            r.append(t)

        for i in r:
            if i==s:
                return True 
        return False