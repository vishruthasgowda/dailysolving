from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        a = b = 0  # two largest absolute values (a >= b)
        for x in nums:
            v = abs(x)
            if v > a:
                a, b = v, a
            elif v > b:
                b = v
        return a * b * 10**5
