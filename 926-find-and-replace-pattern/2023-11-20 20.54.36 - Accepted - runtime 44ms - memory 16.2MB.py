class Solution:
    def findAndReplacePattern(self, words: List[str], pattern: str) -> List[str]:
      res = []
      
      def converter(a):
        prev, s, stack = None, '0', []
        
        for i in range(len(a)):
          if a[i] not in stack:
            stack.append(a[i])
            s += str(i)
          else:
            s += str(stack.index(a[i]))
        return s
      
      p = converter(pattern)
      
      for w in words:
        if converter(w) == p:
          res.append(w)
        
      return res