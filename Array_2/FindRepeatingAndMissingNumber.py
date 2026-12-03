class Solution:
    def findMissingRepeatingNumbers(self, nums):
        n = len(nums)
        freq = [0] * (n + 1)

        for num in nums:
            freq[num] += 1

        repeating = 0
        missing = 0

        for i in range(1, n + 1):
            if freq[i] == 2:
                repeating = i
            elif freq[i] == 0:
                missing = i

        return [repeating, missing]
