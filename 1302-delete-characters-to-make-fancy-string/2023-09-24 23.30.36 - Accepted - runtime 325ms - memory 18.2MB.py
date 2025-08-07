class Solution:
  def makeFancyString(self, s: str) -> str:
    stack,c, prev = [], 1, None
    for char in s:
      if prev and prev == char:
        c +=1
        if c < 3: stack.append(char)
      else:
        stack.append(char)
        c = 1
      prev = char
      
    return ''.join(stack)