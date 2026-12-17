
class Solution:
    def getFloorAndCeil(self, nums, x):
        left = 0
        right = len(nums) - 1

        floor_value = -1
        ceil_value = -1

        while left <= right:
            mid = left + (right - left) // 2

            if nums[mid] == x:
                return [x, x]

            elif nums[mid] < x:
                floor_value = nums[mid]
                left = mid + 1

            else:
                ceil_value = nums[mid]
                right = mid - 1

        return [floor_value, ceil_value]
