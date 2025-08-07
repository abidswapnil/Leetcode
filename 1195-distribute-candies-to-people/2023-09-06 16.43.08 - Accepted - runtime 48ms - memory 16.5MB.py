from typing import List


class Solution:
  def distributeCandies(self, candies: int, num_people: int) -> List[int]:
    i, j, temp = 0, 0, 0
    stack = []

    while candies > 0:
      while i < num_people:
        expected_candies = j * temp + i + 1
        
        if len(stack) < num_people:
          if candies >= expected_candies:
            stack.append(expected_candies)
            candies -= expected_candies
            i += 1
          else:
            stack.append(candies)
            candies -= candies
          
        else:
          if candies >= expected_candies:
            stack[i] += expected_candies
            candies -= expected_candies
            i += 1
          else:
            stack[i] += candies
            candies -= candies
            break
      
      if j == 0:
        temp = stack[i - 1]
      
      i = 0
      j += 1
    
    return stack


s = Solution()
print(s.distributeCandies(candies = 7, num_people = 4))
