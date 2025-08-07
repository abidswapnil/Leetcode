class Solution:
    def evaluate(self, s: str, knowledge: List[List[str]]) -> str:
      dic = defaultdict()
      for key, val in knowledge:
        dic[key] = val
      
      res = ''
      open = 0
      i = 0
      
      while i < len(s):
        temp = ''
        while open and s[i] != ')':
          temp += s[i]
          i += 1
        if s[i] == '(': open += 1
        elif s[i] == ')':
          if temp in dic: res += dic[temp]
          else: res += '?'
          open -= 1
        if s[i].isalpha(): res += s[i]
        i += 1
        
      return res  