class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = [] # position, time
        cars = [] # position, time

        for i in range(len(position)):
            time = (target - position[i]) / speed[i]
            cars.append((position[i], time))
        
        cars.sort() #sorts based on position
        #print(cars)

        fleets = 0

        while (cars):
            _, fleet_time = cars.pop()
            print(fleet_time)
            fleets += 1
            while cars and cars[-1][1] <= fleet_time:
                cars.pop()
        
        return fleets