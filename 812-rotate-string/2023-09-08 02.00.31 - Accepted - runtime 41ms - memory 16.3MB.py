class Solution:
  def rotateString(self, s: str, goal: str) -> bool:
    if len(s) == len(goal):
      goal = goal * 2
      return s in goal
    return False

s = Solution()
print(s.rotateString(s = "aa", goal = "a"))