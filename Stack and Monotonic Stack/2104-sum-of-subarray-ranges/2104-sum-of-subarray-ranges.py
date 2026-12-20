class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans = 0
        for i in range(len(nums)):
            l = h = nums[i]
            for j in range(i + 1, len(nums)):
                l = min(l, nums[j])
                h = max(h, nums[j])
                ans += (h-l)
        return ans
