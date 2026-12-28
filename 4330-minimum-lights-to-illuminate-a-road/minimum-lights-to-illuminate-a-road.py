
class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Step 1: Mark existing bulb coverage
        for i in range(n):
            if lights[i] > 0:
                l = max(0, i - lights[i])
                r = min(n - 1, i + lights[i])

                diff[l] += 1
                diff[r + 1] -= 1

        # Step 2: Find invisible positions
        ans = 0
        cover = 0
        visible = [False] * n

        for i in range(n):
            cover += diff[i]
            visible[i] = cover > 0

        # Step 3: Greedy placement
        i = 0

        while i < n:
            if visible[i]:
                i += 1
            else:
                pos = min(i + 1, n - 1)

                l = max(0, pos - 1)
                r = min(n - 1, pos + 1)

                # Mark new bulb coverage
                for j in range(l, r + 1):
                    visible[j] = True

                ans += 1
                i = r + 1

        return ans
