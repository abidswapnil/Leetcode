class Solution:
    def isLongPressedName(self, name: str, typed: str) -> bool:
      n, t = [], []
      for i in range(len(name)):
        if n and n[-1][0] == name[i]:
          n[-1][1] += 1
        else:
          n.append([name[i], 1])
      
      for j in range(len(typed)):
        if t and t[-1][0] == typed[j]:
          t[-1][1] += 1
        else:
          t.append([typed[j], 1])
          
      if len(n) != len(t): return False
      
      for i in range(len(n)):
        if n[i][0] != t[i][0] or n[i][1] > t[i][1]:
          return False
        
      return True