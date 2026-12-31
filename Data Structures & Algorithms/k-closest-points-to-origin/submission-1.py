class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        max_heap =[]

        for x, y in points:
            distance_squared = x*x + y*y
            heapq.heappush(max_heap, (-distance_squared, x, y))
            if len(max_heap)>k:
                heapq.heappop(max_heap)

        result = []

        for neg_distance, x, y in max_heap:
            result.append([x, y])

        return result