from collections import defaultdict
class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split(" ")
        if(len(pattern) != len(words)):
            return False
        charToWordDict, wordToCharDict = {}, {}
        for i in range(len(pattern)):
          ch,word = pattern[i], words[i]
          if (ch in charToWordDict and charToWordDict[ch] != word) or (word in wordToCharDict and wordToCharDict[word] != ch):
            return False
          charToWordDict[ch] = word
          wordToCharDict[word] = ch
        return True
    def isValid(self, pattern: str, s: str, exp_res: bool):
       act_res = self.wordPattern1(pattern=pattern, s=s)
       if act_res == exp_res:
          print(f"Success: pattern:{pattern} and s: {s}")
       else:
          print(f"Failed: pattern:{pattern} and s: {s}")


obj= Solution()
# obj.isValid( pattern = "abba", s = "dog cat cat dog", exp_res=True)
# obj.isValid(pattern = "abba", s = "dog cat cat fish", exp_res=False)
# obj.isValid(pattern = "aaa", s = "aa aa aa aa", exp_res=False)
obj.isValid(pattern = "abc", s = "b c a", exp_res=True)