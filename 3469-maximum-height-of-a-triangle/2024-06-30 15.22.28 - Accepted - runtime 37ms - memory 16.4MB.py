class Solution:
    def maxHeightOfTriangle(self, red: int, blue: int) -> int:
      h, i, r, b = 1, 1, red, blue

      while True:
        if h % 2: red -= h
        else: blue -= h
        if red < 0 or blue < 0:
          break
        h += 1

      while True:
        if i % 2: b -= i
        else: r -= i
        if r < 0 or b < 0:
          break
        i += 1

      return max(h, i) - 1