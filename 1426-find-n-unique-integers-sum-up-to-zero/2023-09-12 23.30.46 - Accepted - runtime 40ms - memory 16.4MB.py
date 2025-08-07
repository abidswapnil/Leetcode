class Solution:
  def sumZero(self, n: int) -> list[int]:
    output = []
    res = [x for x in range(n)]
    i = 1
    if n % 2 != 0:
      output.append(0)
    while len(output) < n:
      output.extend([res[i], -res[i]])
      i+=1
      
    return output

s = Solution()
print(s.sumZero(n=6))