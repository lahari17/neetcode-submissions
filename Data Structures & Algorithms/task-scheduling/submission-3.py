class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)

        max_frequency = max(counts.values())

        max_frequency_tasks = 0

        for count in counts.values():
            if count == max_frequency:
                max_frequency_tasks +=1

        number_of_blocks = max_frequency - 1

        block_size = n + 1

        required_intervals = (number_of_blocks * block_size + max_frequency_tasks)

        return max(len(tasks), required_intervals)