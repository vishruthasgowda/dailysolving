class Solution:
    def friendRequests(
        self, n: int, restrictions: List[List[int]], requests: List[List[int]]
    ) -> List[bool]:
        parent = list(range(n))
        result = []

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        for u, v in requests:
            pu = find(u)
            pv = find(v)

            if pu == pv:
                result.append(True)
                continue

            allowed = True

            for x, y in restrictions:
                px = find(x)
                py = find(y)

                if (px == pu and py == pv) or (px == pv and py == pu):
                    allowed = False
                    break

            if allowed:
                parent[pu] = pv

            result.append(allowed)

        return result
