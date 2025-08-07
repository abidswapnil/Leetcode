class Solution:
  def getEncryptedString(self, s: str, k: int) -> str:
    p = list(s)
    
    for i in range(len(s)):
      p[i] = s[(i+k) % len(s)]
    
    return ''.join(p)