class Solution:
  def binaryGap(self, n: int) -> int:
    num = bin(n)[2:]
    largest_distance = 0
    stack = []
    i = 0
    
    while i < len(num):
      if num[i] == "1" and num[i] in stack:
        stack.append(num[i])
        distance = len(stack)-1
        if distance > largest_distance:
          largest_distance = distance
        stack.clear()
      else:
        stack.append(num[i])
        i+=1
      
    return largest_distance

s = Solution()
print(s.binaryGap(n=22))