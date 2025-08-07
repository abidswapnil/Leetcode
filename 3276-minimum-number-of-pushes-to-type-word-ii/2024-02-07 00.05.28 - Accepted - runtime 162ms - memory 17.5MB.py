class Solution:
    def minimumPushes(self, word: str) -> int:
      c = Counter(word)
      a = sorted(list(c.keys()), key=lambda x:c[x])
      stack = [[]]
      
      while a:
        while a and len(stack[-1]) < 8:
          stack[-1] += [a.pop()]
        if a: stack += [[a.pop()]]
      
      res = 0
      for i in range(len(stack)):
        for key in stack[i]: res += c[key]*(i+1)
        
      return res
      
        