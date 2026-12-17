class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        n = len(points)

        parent = [i for i in range(n)]
        rank = [1] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            
            return parent[x]

        def union(x, y):
            p1 = find(x)
            p2 = find(y)

            if p1 == p2:
                return False

            if rank[p1] > rank[p2]:
                parent[p2] = p1
                rank[p1]+=rank[p2]
            else:
                parent[p1] = p2
                rank[p2]+=rank[p1]

            return True

        edges = []

        for i in range(n):
            for j in range(i+1, n):

                x1, y1 = points[i]
                x2, y2 = points[j]

                distance = abs(x1-x2) + abs(y1-y2)

                edges.append((distance, i, j))

        edges.sort()

        total_distance = 0
        count = 0

        for dist, u, v in edges:
            if union(u, v):
                total_distance += dist
                count+=1

            if count == n-1:
                break

        return total_distance