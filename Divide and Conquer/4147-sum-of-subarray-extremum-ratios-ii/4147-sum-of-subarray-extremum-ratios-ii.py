from typing import List

class Solution:
    def extremumRatioSum(self, nums: List[int]) -> float:
        def solve(l: int, r: int) -> float:
            if l == r:
                return 1.0

            mid = (l + r) // 2

            ans = solve(l, mid) + solve(mid + 1, r)
            
            m = r - mid
            rmax = [0] * m
            rmin = [0] * m
            p_max = [0.0] * (m + 1)
            p_inv = [0.0] * (m + 1)
            p_rat = [0.0] * (m + 1)

            mx = mn = nums[mid + 1]
            for k in range(m):
                x = nums[mid + 1 + k]
                if x > mx: mx = x
                if x < mn: mn = x
                rmax[k] = mx
                rmin[k] = mn
                p_max[k + 1] = p_max[k] + mx
                p_inv[k + 1] = p_inv[k] + 1.0 / mn
                p_rat[k + 1] = p_rat[k] + mx / mn

            p1 = p2 = 0
            lmx = lmn = nums[mid]

            for i in range(mid, l - 1, -1):
                x = nums[i]
                if x > lmx: lmx = x
                if x < lmn: lmn = x
                while p1 < m and rmax[p1] <= lmx:
                    p1 += 1
                while p2 < m and rmin[p2] >= lmn:
                    p2 += 1

                a, b = min(p1, p2), max(p1, p2)

                ans += a * (lmx / lmn)

                if p1 < p2:
                    ans += (p_max[b] - p_max[a]) / lmn
                else:
                    ans += lmx * (p_inv[b] - p_inv[a])

                ans += p_rat[m] - p_rat[b]

            return ans

        return solve(0, len(nums) - 1)
