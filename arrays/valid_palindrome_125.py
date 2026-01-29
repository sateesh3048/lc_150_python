class ValidPalindrome:

  def isPalindrome(self, s: str) -> bool:
    alpha_numerics = [ch for ch in s.lower() if ch.isalnum()]
    left, right = 0, len(alpha_numerics)-1

    while left < right:
      ch1 = alpha_numerics[left]
      ch2 = alpha_numerics[right]
      if ch1 != ch2:
        return False
      left += 1
      right -= 1
    return True

obj = ValidPalindrome()
s = "A man, a plan, a canal: Panama"
print(obj.isPalindrome(s))
print(obj.isPalindrome("madam"))

