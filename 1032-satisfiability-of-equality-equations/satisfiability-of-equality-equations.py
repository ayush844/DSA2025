class Solution:
    def equationsPossible(self, equations: list[str]) -> bool:
        parent = {}
        rank = {}

        def find(x):
            if x not in parent:
                parent[x] = x
                rank[x] = 1

            if parent[x] != x:
                parent[x] = find(parent[x])

            return parent[x]


        def union(i, j):
            p1 = find(i)
            p2 = find(j)

            if p1 == p2:
                return

            if rank[p1] > rank[p2]:
                parent[p2] = p1
                rank[p1] += rank[p2]
            else:
                parent[p1] = p2
                rank[p2] += rank[p1]

        for eq in equations:
            if eq[1] == '=':
                union(eq[0], eq[3])

        for eq in equations:
            if eq[1] == '!':
                if find(eq[0]) == find(eq[3]):
                    return False

        return True