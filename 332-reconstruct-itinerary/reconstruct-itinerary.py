class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        adj = {}

        for src, to in tickets:
            if src not in adj:
                adj[src] = []
            adj[src].append(to)

        for src in adj:
            adj[src].sort(reverse=True)

        result = []

        def dfs(node):

            while (node in adj) and adj[node]:
                nei = adj[node].pop()
                dfs(nei)

            result.append(node)

        dfs("JFK")

        return result[::-1]