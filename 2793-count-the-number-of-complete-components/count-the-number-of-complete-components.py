class Solution:
    def countCompleteComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = [[] for _ in range(n)]

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        visited = set([])

        def dfs(node):
            visited.add(node)
            component.append(node)

            for neighour in graph[node]:
                if neighour not in visited:
                    dfs(neighour)

        count = 0

        for node in range(n):
            if node not in visited:
                component = []
                dfs(node)

                k = len(component)

                if all(len(graph[node]) == k-1 for node in component):
                    count+=1

        return count