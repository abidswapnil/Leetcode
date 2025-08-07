class Solution:
  def finalValueAfterOperations(self, operations: list[str]) -> int:
    map = {"X++": 1, "++X": 1, "X--": -1, "--X": -1}
    
    res = 0
    for op in operations: res += map[op]
      
    return res
