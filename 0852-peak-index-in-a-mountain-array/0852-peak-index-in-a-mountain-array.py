class Solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        # --------------
        # First Solution
        # --------------      
        # def checkMiddle(l, r):
        #     if r - l < 2:
        #         return l if arr[l] > arr[r] else r

        #     mid = (l + r) // 2 # rounded to the left
        #     if arr[mid] >= arr[mid-1] and arr[mid] >= arr[mid+1]:
        #         return mid
        #     elif arr[mid] >= arr[mid-1]:
        #         return checkMiddle(mid+1, r)
        #     else: # arr[mid] >= arr[mid+1]
        #         return checkMiddle(l, mid)
        
        # n = len(arr)
        # return checkMiddle(0, n-1)

        # ---------------
        # Second Solution
        # ---------------
        n = len(arr)
        s, e = 0, n
        while e > s:
            m = (s+e) // 2 
            if (m == 0 or arr[m] > arr[m-1]) and (m == n-1 or arr[m] > arr[m+1]):
                return m
            elif m > 0 and arr[m] < arr[m-1]:
                e = m
            elif m < n - 1 and arr[m] < arr[m+1]:
                s = m + 1
        return s