from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        degree_diff = defaultdict(int)  
        
        for u, v in pairs:
            adj[u].append(v)
            degree_diff[u] += 1
            degree_diff[v] -= 1

        start_node = pairs[0][0]
        for node, diff in degree_diff.items():
            if diff == 1:
                start_node = node
                break

        stack = [start_node]
        path = []
        
        while stack:
            curr = stack[-1]
            if adj[curr]:
                next_node = adj[curr].pop()
                stack.append(next_node)
            else:
                path.append(stack.pop())
                
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]