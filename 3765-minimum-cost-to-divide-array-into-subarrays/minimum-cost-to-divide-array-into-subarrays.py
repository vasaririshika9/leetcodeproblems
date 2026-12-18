class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:

        n = len(nums)

        prefixNums = [0] * n
        prefixCost = [0] * (n + 1)
        suffixCost = [0] * (n + 1)

        # Prefix sum of nums
        for i in range(n):
            prefixNums[i] = nums[i]
            if i > 0:
                prefixNums[i] += prefixNums[i - 1]

        # Prefix sum of cost
        for i in range(n):
            prefixCost[i + 1] = prefixCost[i] + cost[i]

        # Suffix sum of cost
        for i in range(n - 1, -1, -1):
            suffixCost[i] = suffixCost[i + 1] + cost[i]

        dp = [float('inf')] * (n + 1)
        dp[n] = 0

        # DP
        for i in range(n - 1, -1, -1):
            for j in range(i, n):

                segmentCost = prefixCost[j + 1] - prefixCost[i]

                current = (
                    dp[j + 1]
                    + prefixNums[j] * segmentCost
                    + k * suffixCost[i]
                )

                dp[i] = min(dp[i], current)

        return dp[0]
