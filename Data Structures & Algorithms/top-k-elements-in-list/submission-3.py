import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        heap = []
        d = {}    
        for num in nums:
            d[num] = d.get(num, 0) + 1
        for key, value in d.items():
            heapq.heappush(heap, (value, key))
            if len(heap) > k:
                heapq.heappop(heap)
        
        res = []
        while len(heap) != 0:
            res.append(heapq.heappop(heap)[1])
        return res


