class Solution(object):
    def searchRange(self, nums, target):
        def find_bound(find_first):
            left, right = 0, len(nums) - 1
            bound = -1

            while left <= right:
                mid = (left + right) // 2
                if nums[mid] == target:
                    bound = mid
                    if find_first:
                        right = mid - 1
                    else:
                        left = mid + 1
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1

            return bound

        first = find_bound(True)
        if first == -1:
            return [-1, -1]

        last = find_bound(False)
        return [first, last]


sol = Solution()
print(sol.searchRange([5, 7, 7, 8, 8, 10], 8)) 
     