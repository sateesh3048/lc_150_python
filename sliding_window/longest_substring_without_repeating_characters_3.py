from comparision_module import compare


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_len = 0
        left = 0
        last_seen = {}
        for right, ch in enumerate(s):
            if ch in last_seen and last_seen[ch] >= left:
                left = last_seen[ch] + 1
            last_seen[ch] = right
            max_len = max(max_len, right-left+1)
        return max_len


# Tc-1
solution = Solution()
res = solution.lengthOfLongestSubstring("abcde")
compare(res, 5)

# Tc-2
solution = Solution()
res = solution.lengthOfLongestSubstring("")
compare(res, 0)
# Tc-3
solution = Solution()
res = solution.lengthOfLongestSubstring("a")
compare(res, 1)
# Tc-4
solution = Solution()
res = solution.lengthOfLongestSubstring("ab")
compare(res, 2)
# Tc-5
solution = Solution()
res = solution.lengthOfLongestSubstring("aa")
compare(res, 1)
# Tc-6
solution = Solution()
res = solution.lengthOfLongestSubstring("abcabcbb")
compare(res, 3)
# Tc-7
solution = Solution()
res = solution.lengthOfLongestSubstring("bbbbb")
compare(res, 1)
# Tc-8
solution = Solution()
res = solution.lengthOfLongestSubstring("pwwkew")
compare(res, 3)

# Tc-9
solution = Solution()
res = solution.lengthOfLongestSubstring("dvdf")
compare(res, 3)
# Tc-10
solution = Solution()
res = solution.lengthOfLongestSubstring("ababcabcdabcde")
compare(res, 5)
