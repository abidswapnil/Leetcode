class Solution:
  def numDifferentIntegers(self, word: str) -> int:
    n, stack = '', []
    for char in word:
      if char.isdigit():
        n +=char
      else:
        stack.append(int(n)) if n else None
        n = ''
    stack.append(int(n)) if n else None
    return len(set(stack))
        

s = Solution()
print(s.numDifferentIntegers(word = "12ab3410id"))