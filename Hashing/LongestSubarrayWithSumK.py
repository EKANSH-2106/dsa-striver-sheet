def longestSubarray(self, nums, k):
    count=0
    for i in range(len(nums)):
        current=0
        for j in range(i,len(nums)):
            current+=nums[j]
            if current==k:
                count=max(count,j-i+1)
    return count
