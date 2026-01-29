class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        dict = {}
        for ch in magazine:
          dict[ch] = dict.get(ch,0)+1
        for ch in ransomNote:
          if ch not in dict or dict[ch] <=0:
            return False
          dict[ch] -= 1
        return True

solution_obj = Solution()
print(solution_obj.canConstruct(ransomNote="aa", magazine="aab"))
print(solution_obj.canConstruct(ransomNote="a", magazine="b"))
print(solution_obj.canConstruct(ransomNote="aa", magazine="ab"))

        