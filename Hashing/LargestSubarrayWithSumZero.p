def maxLen(self, arr):
    s = 0
    mp = {}
    ans = 0

    for i in range(len(arr)):
        s += arr[i]

        if s == 0:
            ans = max(ans, i + 1)

        if s in mp:
            ans = max(ans, i - mp[s])
        else:
            mp[s] = i

    return ans
