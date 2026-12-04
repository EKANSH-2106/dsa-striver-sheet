class Solution:
    def numberOfInversions(self, nums):
        def mergeSort(arr):
            if len(arr) <= 1:
                return 0

            mid = len(arr) // 2
            left = arr[:mid]
            right = arr[mid:]

            count = mergeSort(left) + mergeSort(right)

            i = j = 0
            temp = []

            while i < len(left) and j < len(right):
                if left[i] <= right[j]:
                    temp.append(left[i])
                    i += 1
                else:
                    temp.append(right[j])
                    j += 1
                    count += len(left) - i

            arr[:] = temp + left[i:] + right[j:]
            return count

        return mergeSort(nums)
