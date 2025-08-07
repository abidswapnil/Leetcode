class Solution:
  def reformat(self, s: str) -> str:
    alpha = [x for x in s if x.isalpha()]
    num = [y for y in s if y.isdigit()]
    count_diff = abs(len(alpha) - len(num))
    reformatted = ''
    
    a = alpha if len(alpha) > len(num) else num
    b = alpha if len(alpha) < len(num) else num
    
    if count_diff == 1:
      for i, j in zip(a, b):
        reformatted += i + j
      return reformatted+a[-1]
    elif not count_diff:
      for i, j in zip(alpha, num):
        reformatted += i + j
      return reformatted
    else:
      return ""


s = Solution()
print(s.reformat(s="ab123"))
