import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        max_heap = [-s for s in stones]
        heapq.heapify(max_heap)

        while len(max_heap) > 1:
        
            # heappop removes the stones from the heap, so it automatically deals with the case x == y.
            heaviest = heapq.heappop(max_heap)
            second_heaviest = heapq.heappop(max_heap)

            if heaviest != second_heaviest:
                heapq.heappush(max_heap, heaviest - second_heaviest)
        return -max_heap[0] if max_heap else 0

            
