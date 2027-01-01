class Solution:
    def reorganizeString(self, s: str) -> str:
        counts = Counter(s)
        max_heap = []

        for char, count in counts.items():
            heapq.heappush(max_heap, (-count, char))

        result = []

        previous_count = 0
        previous_char = ""

        while max_heap:
            count, char = heapq.heappop(max_heap)
            result.append(char)
            count +=1

            if previous_count < 0:
                heapq.heappush(max_heap, (previous_count, previous_char))

            previous_count = count
            previous_char = char

        if len(result) != len(s):
            return ""

        return "".join(result)
