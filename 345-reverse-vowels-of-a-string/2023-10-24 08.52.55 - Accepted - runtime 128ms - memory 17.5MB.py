class Solution:
    def reverseVowels(self, s: str) -> str:
      stack, v, _s = [], ['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U'], list(s)
      
      for i in range(len(s)):
        if _s[i] in v:
          stack.append(_s[i])
          _s[i] = 0
      
      stack.reverse()
      
      for j in range(len(_s)):
        if not _s[j]:
          _s[j] = stack[0]
          stack.pop(0)
      
      return ''.join(_s)