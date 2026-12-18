
from typing import List

class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        left = 0
        right = len(nums)

        # Find first occurrence
        while left < right:
            middle = (left + right) // 2

            if nums[middle] >= target:
                right = middle
            else:
                left = middle + 1

        first = left

        # Target does not exist
        if first == len(nums) or nums[first] != target:
            return [-1, -1]

        left = 0
        right = len(nums)

        # Find last occurrence
        while left < right:
            middle = (left + right) // 2

            if nums[middle] > target:
                right = middle
            else:
                left = middle + 1

        last = left - 1

        return [first, last]
