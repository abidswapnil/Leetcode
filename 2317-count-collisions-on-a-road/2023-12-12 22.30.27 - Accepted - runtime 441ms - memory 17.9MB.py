class Solution:
    def countCollisions(self, directions: str) -> int:
      m = {"RL":2, "RS": 1, "SL": 1}
      stack, collisions = [], 0
      
      for dir in directions:
        if stack and stack[-1]+dir in m:
          collisions += m[stack[-1]+dir]
          
          while len(stack) >= 2 and stack[-2] == 'R':
            collisions += m[stack[-1]+'S']
            stack.pop()
          stack[-1] = 'S'
        else:
          stack.append(dir)
      
      return collisions