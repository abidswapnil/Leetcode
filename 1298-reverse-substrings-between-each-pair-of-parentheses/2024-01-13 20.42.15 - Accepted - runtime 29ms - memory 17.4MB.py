class Solution:
    def reverseParentheses(self, s: str) -> str:
      stack, res = list(s), []
      
      for i in range(len(s)):
        if stack[i] == '(':
          res.append(['(', i])
        elif stack[i] == ')':
          id = res[-1][1]
          stack[id+1:i] = stack[id+1:i][::-1]
          res.pop()
      
      return ''.join([x for x in stack if x not in '()'])