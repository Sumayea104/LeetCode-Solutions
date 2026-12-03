from collections import defaultdict, deque


class Solution:
    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        next_group = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group
                next_group += 1

        total_groups = next_group

        item_graph: list[list[int]] = [[] for _ in range(n)]
        item_indegree = [0] * n

        group_graph: list[set[int]] = [set() for _ in range(total_groups)]
        group_indegree = [0] * total_groups

        for v in range(n):
            gv = group[v]
            for u in beforeItems[v]:
                item_graph[u].append(v)
                item_indegree[v] += 1

                gu = group[u]
                if gu != gv and gv not in group_graph[gu]:
                    group_graph[gu].add(gv)
                    group_indegree[gv] += 1

        def topo_sort(
            num_nodes: int, adj: list[list[int]] | list[set[int]], indegree: list[int]
        ) -> list[int]:
            q = deque(i for i in range(num_nodes) if indegree[i] == 0)
            order: list[int] = []
            while q:
                node = q.popleft()
                order.append(node)
                for nxt in adj[node]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        q.append(nxt)
            return order if len(order) == num_nodes else []

        group_order = topo_sort(total_groups, group_graph, group_indegree)
        if not group_order:
            return []

        item_order = topo_sort(n, item_graph, item_indegree)
        if not item_order:
            return []

        grouped_items: list[list[int]] = [[] for _ in range(total_groups)]
        for item in item_order:
            grouped_items[group[item]].append(item)

        result: list[int] = []
        for g in group_order:
            result.extend(grouped_items[g])

        return result