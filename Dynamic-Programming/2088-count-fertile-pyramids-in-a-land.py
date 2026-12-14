from typing import List


class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        def count(g: List[List[int]]) -> int:
            m, n = len(g), len(g[0])
            total = 0
            prev = [0] * n

            for i in range(m - 1, -1, -1):
                cur = [0] * n
                for j in range(n):
                    if g[i][j] == 1:
                        if i == m - 1 or j == 0 or j == n - 1:
                            cur[j] = 1
                        else:
                            cur[j] = 1 + min(
                                prev[j - 1], prev[j], prev[j + 1]
                            )
                        total += cur[j] - 1
                prev = cur

            return total

        return count(grid) + count(grid[::-1])
