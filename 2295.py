class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        index = {num: i for i, num in enumerate(nums)}

        for old, new in operations:
            i = index[old]
            nums[i] = new
            index[new] = i
            del index[old]

        return nums
