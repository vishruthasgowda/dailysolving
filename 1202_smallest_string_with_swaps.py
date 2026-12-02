
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            root_x = find(x)
            root_y = find(y)

            if root_x != root_y:
                parent[root_y] = root_x

        # Connect indices that can be swapped
        for a, b in pairs:
            union(a, b)

        # Group indices by connected components
        groups = {}

        for i in range(n):
            root = find(i)

            if root not in groups:
                groups[root] = []

            groups[root].append(i)

        # Sort characters within each component
        result = list(s)

        for indices in groups.values():
            chars = sorted(result[i] for i in indices)

            for i, char in zip(sorted(indices), chars):
                result[i] = char

        return ''.join(result)
