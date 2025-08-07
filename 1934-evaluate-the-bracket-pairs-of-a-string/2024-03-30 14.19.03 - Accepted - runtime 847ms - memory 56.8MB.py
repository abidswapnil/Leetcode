class Solution:
    def evaluate(self, s: str, knowledge: List[List[str]]) -> str:
      dic = defaultdict()
      for key, val in knowledge:
        dic[key] = val
      
      res = ''
      opened, i = 0, 0
      
      while i < len(s):
        temp = ''
        while opened and s[i] != ')':
          temp += s[i]
          i += 1
        if s[i] == '(': opened += 1
        if s[i].isalpha(): res += s[i]
        if s[i] == ')':
          res += dic.get(temp, '?')
          opened -= 1

        i += 1
        
      return res  