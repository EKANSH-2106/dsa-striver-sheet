
class Solution:
    def countOccurrences(self, arr, target):
        first = self.lowerBound(arr, target)
        last = self.upperBound(arr, target)
        return last - first

    def lowerBound(self, arr, target):
        low, high = 0, len(arr)

        while low < high:
            mid = (low + high) // 2

            if arr[mid] >= target:
                high = mid
            else:
                low = mid + 1

        return low

    def upperBound(self, arr, target):
        low, high = 0, len(arr)

        while low < high:
            mid = (low + high) // 2

            if arr[mid] > target:
                high = mid
            else:
                low = mid + 1

        return low
