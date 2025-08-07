class Solution:
  def areNumbersAscending(self, s: str) -> bool:
    res = [int(x) for x in s.split() if x.isdigit()]
    for i in range(len(res)-1):
      if res[i+1] <= res[i]:
        return False
    return True  