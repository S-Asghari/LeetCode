import heapq

class MedianFinder:

    def __init__(self):
        self.small_half = [] # max heap
        self.large_half = [] # min heap


    def addNum(self, num: int) -> None:
        heapq.heappush_max(self.small_half, num)
        
        if (self.large_half and self.small_half[0] > self.large_half[0]) or \
            len(self.small_half) > len(self.large_half) + 1:
            med1 = heapq.heappop_max(self.small_half)
            heapq.heappush(self.large_half, med1)
        
        if len(self.large_half) > len(self.small_half) + 1:
            med2 = heapq.heappop(self.large_half)
            heapq.heappush_max(self.small_half, med2)


    def findMedian(self) -> float:
        if len(self.small_half) > len(self.large_half):
            return self.small_half[0]
        if len(self.large_half) > len(self.small_half):
            return self.large_half[0]
        return (self.small_half[0] + self.large_half[0]) / 2


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()