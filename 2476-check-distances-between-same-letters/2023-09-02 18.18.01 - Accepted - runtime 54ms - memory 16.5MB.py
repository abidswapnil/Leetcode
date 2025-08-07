class Solution:
  def checkDistances(self, s: str, distance) -> bool:
    alpha = {0: 'a', 1: 'b', 2: 'c', 3: 'd', 4: 'e', 5: 'f', 6: 'g', 7: 'h',
             8: 'i', 9: 'j', 10: 'k', 11: 'l', 12: 'm', 13: 'n', 14: 'o', 15: 'p',
             16: 'q', 17: 'r', 18: 's', 19: 't', 20: 'u', 21: 'v', 22: 'w', 23: 'x', 24: 'y', 25: 'z'}
   
    stack = []
    
    for i in range(len(distance)):
      if alpha[i] in s:
        res = [j for j in range(len(s)) if s[j] == alpha[i]]
        stack.append(res)
    
      for pair in stack:
        start, end = pair
        if end-start-1 != distance[i]:
          return False
        stack.pop()

    return True

s = Solution()
print(s.checkDistances(s="zz", distance = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1]))
