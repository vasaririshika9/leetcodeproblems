class Solution:
    def minDeletion(self, s: str, k: int) -> int:

        d = {}

        for i in s:
            d[i] = d.get(i, 0) + 1

        a = sorted(d.values())

        ans = 0

        while len(a) > k:
            ans += a.pop(0)

        return ans
