class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        ans = 0
        curr = 0

        for i, ch in enumerate(s):
            curr += i - last.get(ch, -1)
            ans += curr
            last[ch] = i

        return ans