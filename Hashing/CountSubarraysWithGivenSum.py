class Solution:
    def subarraySum(self, nums, k):
        count=0
        for i in range(len(nums)):
            current=0
            for j in range(i,len(nums)):
                current+=nums[j]
                if current==k:
                    count+=1
        return count






class Solution:
    def subarraySum(self, nums, k):
        mp = {0: 1}
        s = 0
        count = 0

        for num in nums:
            s += num

            if s - k in mp:
                count += mp[s - k]

            mp[s] = mp.get(s, 0) + 1

        return count
