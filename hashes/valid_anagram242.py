class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict = {}
        for char in s:
            if not char.isspace():
                dict[char] = dict.get(char, 0)+1
        for char in t:
            if not char.isspace():
                if char not in dict:
                    return False
                dict[char] = dict[char]-1
                if dict[char] <=0:
                    del dict[char]

        return len(dict)==0

    def isAnagram1(self, s: str, t: str) -> bool:
        counter = [0]*26
        for char in s:
            if char.isspace():
                continue
            ind = ord(char) - 97
            counter[ind] += 1
        for char in t:
            if char.isspace():
                continue
            ind = ord(char) - 97
            counter[ind] -=1
        return all(c==0 for c in counter)


    def isValid(self, s: str, t: str, exp_res: bool):
       act_res = self.isAnagram1(s, t)
       if act_res == exp_res:
          print(f"Success: s:{s} and t: {t}")
       else:
          print(f"Failed: s:{s} and t: {t}")


obj = Solution()
obj.isValid("anagram", "nagaram", True)
obj.isValid("rat", "car", False)
obj.isValid("welcome", "we lc meo", True)
obj.isValid("I am good boy", "boy am I good", True)
obj.isValid("ab", "a", False)