class Solution(object):

    def longestUniqueSubstring(self, s):
        left = 0
        seen = set()
        max_length = 0
        start_index = 0 

        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1

            seen.add(s[right])

            if right - left + 1 > max_length:
                max_length = right - left + 1
                start_index = left

        return s[start_index : start_index + max_length]

if __name__ == "__main__":
    sol = Solution()
    print(sol.longestUniqueSubstring("abcabcbb"))  
    print(sol.longestUniqueSubstring("bbbbb"))     
    print(sol.longestUniqueSubstring("pwwkew"))    