from functools import lru_cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @lru_cache(None)
        def dfs(i: int, j: int, diff: int) -> bool:
            if i == n and j == m:
                return diff == 0

            # Consume a number from s1: it creates unmatched characters.
            if i < n and s1[i].isdigit():
                num = 0
                k = i
                while k < n and s1[k].isdigit():
                    num = num * 10 + int(s1[k])
                    k += 1
                    if dfs(k, j, diff + num):
                        return True

            # Consume a number from s2: it creates unmatched characters.
            if j < m and s2[j].isdigit():
                num = 0
                k = j
                while k < m and s2[k].isdigit():
                    num = num * 10 + int(s2[k])
                    k += 1
                    if dfs(i, k, diff - num):
                        return True

            # Match a letter from s2 against an unmatched character from s1.
            if diff > 0 and j < m and s2[j].isalpha():
                if dfs(i, j + 1, diff - 1):
                    return True

            # Match a letter from s1 against an unmatched character from s2.
            if diff < 0 and i < n and s1[i].isalpha():
                if dfs(i + 1, j, diff + 1):
                    return True

            # When aligned, the next letters must be equal.
            if diff == 0 and i < n and j < m:
                if s1[i].isalpha() and s2[j].isalpha():
                    if s1[i] == s2[j] and dfs(i + 1, j + 1, 0):
                        return True

            return False

        return dfs(0, 0, 0)
