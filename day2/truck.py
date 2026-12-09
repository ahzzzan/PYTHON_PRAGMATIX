class Solution(object):
    def shipWithinDays(self, weights, days):
        left = max(weights)
        right = sum(weights)

        while left < right:
            mid = (left + right) // 2
            days_needed = 1
            current_load = 0

            for w in weights:
                if current_load + w > mid:
                    days_needed += 1
                    current_load = 0
                current_load += w

            if days_needed <= days:
                right = mid
            else:
                left = mid + 1

        return left


sol = Solution()
result = sol.shipWithinDays([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5)
print("Minimum ship capacity:", result)