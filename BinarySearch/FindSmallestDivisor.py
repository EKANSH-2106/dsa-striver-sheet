
class Solution:
    def smallestDivisor(self, nums, limit):
        low = 1
        high = max(nums)

        while low <= high:
            mid = (low + high) // 2

            total = sum((num + mid - 1) // mid for num in nums)

            if total <= limit:
                high = mid - 1
            else:
                low = mid + 1

        return low
