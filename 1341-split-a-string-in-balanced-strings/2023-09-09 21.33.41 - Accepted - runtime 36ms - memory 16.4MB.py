class Solution:
  def balancedStringSplit(self, s: str) -> int:
    r, l, count = 0, 0, 0
    stack = []
    
    for c in s:
      if r >= 0 and c == 'R':
        stack.append(c)
        r += 1
      if l >= 0 and c == 'L':
        stack.append(c)
        l += 1
      if r == l:
        count += 1
        stack.clear()
        r, l = 0, 0
    
    return count


s = Solution()
print(s.balancedStringSplit(s="LLLLRRRR"))
