class Solution:
    def minSubArrayLen(self, target, nums):
        i = 0
        j = 0
        total = 0
        ans = float("inf")
        while j < len(nums):
            total += nums[j]
            while total >= target:
                ans = min(ans, j - i + 1)
                total -= nums[i]
                i += 1
            j += 1
        return 0 if ans == float("inf") else ans

if __name__ == "__main__":
    sol = Solution()

    print(sol.minSubArrayLen(7, [2, 3, 1, 2, 4, 3]))  
    print(sol.minSubArrayLen(4, [1, 4, 4]))           
    print(sol.minSubArrayLen(11, [1, 1, 1, 1, 1]))   
    