
class Solution:
    def shipWithinDays(self, weights, days):
        low = max(weights)
        high = sum(weights)

        while low < high:
            mid = (low + high) // 2

            required_days = 1
            current_weight = 0

            for weight in weights:
                if current_weight + weight > mid:
                    required_days += 1
                    current_weight = weight
                else:
                    current_weight += weight

            if required_days <= days:
                high = mid
            else:
                low = mid + 1

        return low
