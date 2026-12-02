class Solution:
    def majorityElementTwo(self, nums):
        c1 = c2 = None
        n1 = n2 = 0

        for num in nums:
            if num == c1:
                n1 += 1
            elif num == c2:
                n2 += 1
            elif n1 == 0:
                c1, n1 = num, 1
            elif n2 == 0:
                c2, n2 = num, 1
            else:
                n1 -= 1
                n2 -= 1

        return [x for x in (c1, c2) if nums.count(x) > len(nums)//3]
