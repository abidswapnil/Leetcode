class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
      s = []

      for t in tokens:
        if t in '+-*/':
          b = s.pop()
          a = s.pop()
          if t == '+': s += [b+a]
          elif t == '-': s += [a-b] 
          elif t == '*': s += [b*a]
          elif t == '/':s += [int(a/b)]
        else: s += [int(t)]

      return s[-1]  