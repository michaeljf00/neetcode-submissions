from heapq import heappush, heappop

class MedianFinder:

    def __init__(self):
        self.minheap = []
        self.maxheap = []
        

    def addNum(self, num: int) -> None:
        if not self.minheap or num > self.minheap[0]:
            heappush(self.minheap, num)
        else:
            heappush(self.maxheap, -num)
        
        if len(self.minheap) > len(self.maxheap) + 1:
            heappush(self.maxheap, -heappop(self.minheap))
        elif len(self.maxheap) > len(self.minheap) + 1:
            heappush(self.minheap, -heappop(self.maxheap))

    def findMedian(self) -> float:
        if len(self.minheap) > len(self.maxheap):
            return self.minheap[0]
        elif len(self.maxheap) > len(self.minheap):
            return -self.maxheap[0]
        return (self.minheap[0] + -self.maxheap[0]) / 2

        
        