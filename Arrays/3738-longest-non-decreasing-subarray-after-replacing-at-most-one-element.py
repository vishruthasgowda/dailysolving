from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # L[i]: longest non-decreasing subarray ending at i
        L = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                L[i] = L[i - 1] + 1

        # R[i]: longest non-decreasing subarray starting at i
        R = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                R[i] = R[i + 1] + 1

        ans = 1
        for i in range(n):
            if i > 0:
                ans = max(ans, L[i - 1] + 1)
            if i < n - 1:
                ans = max(ans, R[i + 1] + 1)
            if 0 < i < n - 1 and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, L[i - 1] + 1 + R[i + 1])

        return ans
