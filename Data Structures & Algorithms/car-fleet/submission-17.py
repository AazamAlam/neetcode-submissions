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
        fleet_time = 0

        while (cars):
            if cars[-1][1] <= fleet_time:
                cars.pop()
            else:
                _, fleet_time = cars.pop() 
                fleets += 1
        
        return fleets