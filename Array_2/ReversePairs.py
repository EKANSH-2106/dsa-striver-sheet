class Solution:
    def reversePairs(self, nums):
        def mergeSort(l, r):
            if l >= r:
                return 0

            mid = (l + r) // 2
            count = mergeSort(l, mid) + mergeSort(mid + 1, r)

            j = mid + 1
            for i in range(l, mid + 1):
                while j <= r and nums[i] > 2 * nums[j]:
                    j += 1
                count += j - (mid + 1)

            temp = []
            i, j = l, mid + 1

            while i <= mid and j <= r:
                if nums[i] <= nums[j]:
                    temp.append(nums[i])
                    i += 1
                else:
                    temp.append(nums[j])
                    j += 1

            temp.extend(nums[i:mid + 1])
            temp.extend(nums[j:r + 1])
            nums[l:r + 1] = temp

            return count

        return mergeSort(0, len(nums) - 1)
