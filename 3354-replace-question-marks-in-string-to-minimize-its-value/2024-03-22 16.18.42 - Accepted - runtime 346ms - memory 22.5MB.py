class Solution:
    def minimizeStringValue(self, s: str) -> str:
      s = list(s)
      alphs = {chr(i + 97): 0 for i in range(26)}
      temp, id = [], []
      
      for ch in s:
        if ch != '?': alphs[ch] += 1
        
      p = [[v, k] for k, v in alphs.items()]
      heapq.heapify(p)
      
      for i in range(len(s)):
        if s[i] == '?':
          _, c = heapq.heappop(p)
          alphs[c] += 1
          temp.append(c)
          id.append(i)
          heapq.heappush(p, [alphs[c], c])
      
      temp.sort()
      
      for i in range(len(temp)):
        s[id[i]] = temp[i]
      
      return ''.join(s)