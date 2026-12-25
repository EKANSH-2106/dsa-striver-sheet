
class Solution:
    def floorSqrt(self, n):
        low = 1
        high = n
        answer = 0

        while low <= high:
            mid = (low + high) // 2

            if mid * mid <= n:
                answer = mid
                low = mid + 1
            else:
                high = mid - 1

        return answer
