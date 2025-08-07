class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
      div, summ = divmod(x, 10)
      while div:
        summ += div%10
        div //= 10
      return summ if not x%summ else -1