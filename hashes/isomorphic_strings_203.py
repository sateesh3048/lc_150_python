class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        dict1, dict2 = {}, {}
        for i in range(len(s)):
            ch1, ch2 = s[i], t[i]
            if (ch1 in dict1 and dict1[ch1]  != ch2) or (ch2 in dict2 and dict2[ch2] != ch1):
              return False
            dict1[ch1] = ch2
            dict2[ch2] = ch1
        return True
    def isValid(self, s, t, exp_res):
        act_res = self.isIsomorphic(s,t)
        if act_res== exp_res:
            print(f"success for s: {s} and t: {t}")
        else:
            print(f"Failed for s: {s} and t: {t}")

solution = Solution()
solution.isValid( s = "egg", t = "add", exp_res=True)
solution.isValid( s = "foo", t = "bar", exp_res=False)
solution.isValid( s = "paper", t = "title", exp_res=True)
solution.isValid( s = "badc", t = "baba", exp_res=False)

                