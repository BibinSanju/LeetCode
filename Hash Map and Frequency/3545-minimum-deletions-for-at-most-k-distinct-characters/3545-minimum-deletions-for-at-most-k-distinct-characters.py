class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        c = Counter(s)
        c = dict(sorted(c.items(), key=lambda x: x[1]))
        ans = 0
        for i, (key,v) in enumerate(c.items()):
            if i >= (len(c) - k):
                break
            ans += v
        return ans
