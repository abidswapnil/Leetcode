class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
      s = [] 

      # loop through the tokens
      for t in tokens:
        # if token is an operator
        if t in '+-*/':
          # pop last two elements one by one
          b = s.pop()
          a = s.pop()
          if t == '+': s += [b+a]
          elif t == '-': s += [a-b] 
          elif t == '*': s += [b*a]
          # division always truncates toward zero so, round the figure 
          elif t == '/':s += [int(a/b)] 
        else: s += [int(t)]

      return s[-1]   # result will always be the last element after performing all ops