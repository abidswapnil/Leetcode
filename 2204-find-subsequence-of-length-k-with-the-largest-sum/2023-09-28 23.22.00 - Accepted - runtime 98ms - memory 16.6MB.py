class Solution:
  def maxSubsequence(self, nums: List[int], k: int) -> List[int]:
    n = sorted(nums.copy())
    C = n[len(n)-k:]
    map, res = {}, []
    
    for e in C:
      map[e] = map.get(e, 0) + 1

    for num in nums:
      if num in C:
        if res and res.count(num) < map[num]:
         res.append(num)
        elif not res: res.append(num)
        if len(res) == k: break
    
    return res