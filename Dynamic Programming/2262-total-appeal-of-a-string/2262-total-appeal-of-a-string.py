class Solution:
    def appealSum(self, s: str) -> int:
        n, last, ans = len(s), {}, 0
        for i, c in enumerate(s):
            start = i - last.get(c, -1)
            end = n - i
            ans += start * end
            last[c] = i
        
        return ans
