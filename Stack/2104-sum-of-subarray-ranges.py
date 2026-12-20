class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        def sum_of_max(arr):
            left = [0] * n
            right = [0] * n
            stack = []

            for i in range(n):
                while stack and arr[stack[-1]] <= arr[i]:
                    stack.pop()
                left[i] = i - (stack[-1] if stack else -1)
                stack.append(i)

            stack.clear()

            for i in range(n - 1, -1, -1):
                while stack and arr[stack[-1]] < arr[i]:
                    stack.pop()
                right[i] = (stack[-1] if stack else n) - i
                stack.append(i)

            return sum(arr[i] * left[i] * right[i] for i in range(n))

        total_max = sum_of_max(nums)
        total_min = -sum_of_max([-x for x in nums])
        return total_max - total_min
