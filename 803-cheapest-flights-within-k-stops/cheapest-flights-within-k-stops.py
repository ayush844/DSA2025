class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        adj = [[] for _ in range(n)]

        for u, v, price in flights:
            adj[u].append((v, price))

        prices = [float('inf') for _ in range(n)]

        prices[src] = 0

        queue = deque([(src, 0)])

        stops = 0

        while queue and stops <= k:
            temp = prices[:]

            for _ in range(len(queue)):
                city, price = queue.popleft()

                for nei, cost in adj[city]:
                    new_price = price + cost

                    if new_price < temp[nei]:
                        temp[nei] = new_price
                        queue.append((nei, new_price))

            prices=temp
            stops+=1

        return prices[dst] if prices[dst]!=float('inf') else -1