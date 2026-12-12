class Solution:
    def sortItems(
        self, n: int, m: int, group: List[int], beforeItems: List[List[int]]
    ) -> List[int]:
        from collections import defaultdict, deque

        # Assign a unique group to every ungrouped item
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Build graphs
        item_graph = defaultdict(list)
        group_graph = defaultdict(list)

        item_indegree = [0] * n
        group_indegree = [0] * m

        for i in range(n):
            for prev in beforeItems[i]:
                item_graph[prev].append(i)
                item_indegree[i] += 1

                if group[prev] != group[i]:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        # Topological sort
        def topo_sort(graph, indegree, size):
            queue = deque()

            for i in range(size):
                if indegree[i] == 0:
                    queue.append(i)

            result = []

            while queue:
                node = queue.popleft()
                result.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1
                    if indegree[nei] == 0:
                        queue.append(nei)

            return result if len(result) == size else []

        # Sort groups
        sorted_groups = topo_sort(group_graph, group_indegree, m)

        if not sorted_groups:
            return []

        # Sort items
        sorted_items = topo_sort(item_graph, item_indegree, n)

        if not sorted_items:
            return []

        # Group items according to sorted order
        grouped_items = defaultdict(list)

        for item in sorted_items:
            grouped_items[group[item]].append(item)

        # Build final answer
        result = []

        for g in sorted_groups:
            result.extend(grouped_items[g])

        return result
