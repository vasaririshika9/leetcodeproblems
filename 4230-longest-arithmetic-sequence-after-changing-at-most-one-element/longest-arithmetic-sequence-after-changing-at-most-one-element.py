class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        if n <= 3:
            return n

        L = [2] * n
        R = [2] * n

        # Longest arithmetic subarray ending at i
        for i in range(2, n):
            if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                L[i] = L[i-1] + 1

        # Longest arithmetic subarray starting at i
        for i in range(n-3, -1, -1):
            if nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                R[i] = R[i+1] + 1

        ans = max(max(L), max(R)) + 1
        ans = min(ans, n)

        for i in range(n):

            # Extend only to the left
            if i >= 2:
                ans = max(ans, L[i-1] + 1)

            # Extend only to the right
            if i + 2 < n:
                ans = max(ans, R[i+1] + 1)

            # Join left and right
            if 0 < i < n-1:
                diff = nums[i+1] - nums[i-1]

                if diff % 2 == 0:
                    d = diff // 2

                    left = 1
                    right = 1

                    if i >= 2 and nums[i-1] - nums[i-2] == d:
                        left = L[i-1]

                    if i + 2 < n and nums[i+2] - nums[i+1] == d:
                        right = R[i+1]

                    ans = max(ans, left + 1 + right)

        return min(ans, n)