class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), reverse = True)
        times = []

        for p,s in cars:
            times.append((target-p)/s)

        fleets = 1

        for i in range(1, len(times)):
            if times[i]>times[i-1]:
                fleets = fleets+1
            else:
                times[i] = times[i-1]

            

        return fleets
        