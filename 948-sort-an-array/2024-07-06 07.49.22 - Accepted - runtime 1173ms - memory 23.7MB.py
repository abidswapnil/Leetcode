class Solution:
    def sortArray(self, arr: List[int]) -> List[int]:
        if not arr:
            return arr
        
        n = len(arr)
        size = 1
        
        # Bottom-up merge sort
        while size < n:
            for start in range(0, n, 2 * size):
                mid = min(start + size, n)
                end = min(start + 2 * size, n)
                self.merge(arr, start, mid, end)
            size *= 2
        
        return arr

    def merge(self, arr: List[int], start: int, mid: int, end: int):
        left = arr[start:mid]
        right = arr[mid:end]
        
        i = j = 0
        k = start
        
        # Merge the two halves in a sorted manner
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1
            k += 1
        
        # Append the remaining elements
        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1
        
        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1