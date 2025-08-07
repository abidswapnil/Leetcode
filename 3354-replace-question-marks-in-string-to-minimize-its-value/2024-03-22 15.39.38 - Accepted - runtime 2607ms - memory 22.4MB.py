class Solution:
    def minimizeStringValue(self, s: str) -> str:
      s = list(s)
      alphs = {chr(i + 97): 0 for i in range(26)}
      temp, id = [], []
      
      for ch in s:
        if ch != '?':
          alphs[ch] += 1
          
      p = sorted(alphs.keys(), key=lambda x: alphs[x])
      
      for i in range(len(s)):
        if s[i] == '?':
          s[i] = p[0]
          alphs[s[i]] += 1
          temp.append(s[i])
          id.append(i)
        p = sorted(alphs.keys(), key=lambda x: alphs[x])
      
      temp.sort()
      
      for i in range(len(temp)):
        s[id[i]] = temp[i]
      
      return ''.join(s)