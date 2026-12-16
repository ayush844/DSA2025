class Solution:
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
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

        email_to_name = {}

        for account in accounts:
            name = account[0]
            first_email = account[1]

            for email in account[1:]:
                union(first_email, email)
                email_to_name[email] = name

        groups = {}

        for email in parent:
            root = find(email)

            if root not in groups:
                groups[root] = []

            groups[root].append(email)

        result = []

        for root, emails in groups.items():
            emails.sort()
            name = email_to_name[emails[0]]

            result.append([name] + emails)

        return result