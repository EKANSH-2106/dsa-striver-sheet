
def findKRotation(nums):
    low = 0
    high = len(nums) - 1
    ans = 0

    while low <= high:
        mid = (low + high) // 2

        if nums[low] <= nums[high]:
            return low

        if nums[mid] <= nums[high]:
            ans = mid
            high = mid - 1
        else:
            low = mid + 1

    return ans
