class Solution:
    def evaluate(self, s: str, knowledge: List[List[str]]) -> str:
      dic = defaultdict()
      for key, val in knowledge:
        dic[key] = val
      
      res = ''
      open, i = 0, 0
      
      while i < len(s):
        temp = ''
        while open and s[i] != ')':
          temp += s[i]
          i += 1
        if s[i] == '(': open += 1
        if s[i].isalpha(): res += s[i]
        elif s[i] == ')':
          res += dic[temp] if temp in dic else '?'
          open -= 1

        i += 1
        
      return res  