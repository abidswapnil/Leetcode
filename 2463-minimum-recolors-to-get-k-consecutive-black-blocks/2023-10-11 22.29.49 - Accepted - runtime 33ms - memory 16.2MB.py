class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
      min_count = float('inf')
      
      for i in range(len(blocks)-k+1):
        s = blocks[i:i+k]
        min_count = min(min_count, s.count('W'))
      
      return min_count