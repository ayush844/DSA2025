class Solution:
    def removeStones(self, stones: list[list[int]]) -> int:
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

        for row, col in stones:
            union(row, 'y' + str(col))

        componenets = set()

        for node in parent:
            componenets.add(find(node))

        return len(stones) - len(componenets)