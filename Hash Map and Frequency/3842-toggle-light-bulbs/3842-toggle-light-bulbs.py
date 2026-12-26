class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        c = Counter(bulbs)
        ans = []
        for k, v in c.items():
            if v % 2 != 0:
                heapq.heappush(ans, k)
        return sorted(ans)
