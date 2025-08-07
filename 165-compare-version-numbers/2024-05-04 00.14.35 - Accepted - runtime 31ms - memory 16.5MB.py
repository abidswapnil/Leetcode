class Solution:
  def compareVersion(self, version1: str, version2: str) -> int:
    i, j = 0, 0
    while i < max(len(version2), len(version1)):
      a, b = '', ''
      while i < len(version1) and version1[i] != '.':
        a += version1[i]
        i += 1
      while j < len(version2) and version2[j] != '.':
        b += version2[j]
        j += 1
        
      if a or b:
        if (not b and int(a)) or (a and b and int(a) > int(b)): return 1
        elif (not a and int(b)) or (a and b and int(a) < int(b)): return -1
      i += 1
      j += 1
      
    return 0