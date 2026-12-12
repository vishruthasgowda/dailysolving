from typing import List


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        mapping = {}

        for old, new in mappings:
            mapping.setdefault(old, set()).add(new)

        n, m = len(s), len(sub)

        for i in range(n - m + 1):
            match = True

            for j in range(m):
                if sub[j] != s[i + j]:
                    if s[i + j] not in mapping.get(sub[j], set()):
                        match = False
                        break

            if match:
                return True

        return False
