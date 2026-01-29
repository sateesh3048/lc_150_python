class Solution:
    def is_happy_slow_fast(self, n: int):
        slow = n
        fast = self.square_digits_by_str_conversion(self.square_digits_by_str_conversion(n))

        while (fast != 1) and (slow != fast):
            slow = self.square_digits_by_str_conversion(slow)
            fast = self.square_digits_by_str_conversion(self.square_digits_by_str_conversion(fast))
        return fast == 1

    def is_happy(self, n: int) -> bool:
        visited = set()
        while not (n == 1 or n in visited):
            visited.add(n)
            n = self.squareDigits(n)
        return n == 1

    def square_digits(self, n: int) -> int:
        sum = 0
        while n > 0:
            r = n % 10
            sum += (r * r)
            n = n // 10
        return sum

    def square_digits_by_str_conversion(self, num: int) -> int:
        return sum(int(digit)**2 for digit in str(num))

    def is_valid(self, n: int, exp_res: bool):
        act_res = self.is_happy_slow_fast(n)
        if act_res == exp_res:
            print(f"success for n: {n}")
        else:
            print(f"Failed for n: {n} and act_res: {act_res} and exp_res: {exp_res}")


obj = Solution()
obj.is_valid(19, True)
obj.is_valid(2, False)
obj.is_valid(409, True)
