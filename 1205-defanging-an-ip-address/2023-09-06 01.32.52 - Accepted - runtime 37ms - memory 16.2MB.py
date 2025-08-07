class Solution(object):
  def defangIPaddr(self, address: str) -> str:
    stack = []
    for char in address:
      if char == '.':
        stack.append(f"[{char}]")
      else: stack.append(char)
      
    return ''.join(stack)
s = Solution()
print(s.defangIPaddr(address = "1.1.1.1"))