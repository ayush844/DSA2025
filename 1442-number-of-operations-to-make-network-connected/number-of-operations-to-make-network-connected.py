class Solution:
    def makeConnected(self, n: int, connections: list[list[int]]) -> int:
        if len(connections) < n-1:
            return -1

        parent = {}
        rank = {}

        def find(x):
            if x not in parent:
                parent[x] = x
                rank[x] = 1

            if parent[x] != x:
                parent[x] = find(parent[x])

            return parent[x]

        def union(x, y):
            p1 = find(x)
            p2 = find(y)

            if p1 == p2:
                return

            if rank[p1] > rank[p2]:
                parent[p2] = p1
                rank[p1]+=rank[p2]
            else:
                parent[p1] = p2
                rank[p2]+=rank[p1]

        for u, v in connections:
            union(u, v)
        count = 0
        for i in range(n):
            if find(i) == i:
                count+=1

        return count-1