class Solution:
    def subarraysWithSumK(self, nums, k):
        mp = {0: 1}
        xr = 0
        cnt = 0

        for num in nums:
            xr ^= num

            x = xr ^ k
            cnt += mp.get(x, 0)

            mp[xr] = mp.get(xr, 0) + 1

        return cnt
