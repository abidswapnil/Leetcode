class Solution:
    def minimizeStringValue(self, s: str) -> str:
      s = list(s)
      map = {chr(i + 97): 0 for i in range(26)}
      
      for ch in s:
        if ch != '?': map[ch] += 1
        
      q = [[v, k] for k, v in map.items()]
      heapq.heapify(q)
      
      letter, ids = [], []
      
      for i in range(len(s)):
        if s[i] == '?':
          _, c = heapq.heappop(q)
          map[c] += 1
          letter.append(c)
          ids.append(i)
          heapq.heappush(q, [map[c], c])
      
      letter.sort()
      
      for i in range(len(letter)):
        s[ids[i]] = letter[i]
      
      return ''.join(s)