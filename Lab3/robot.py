class Robot:
    def __init__(self, ID, location, online=True):
        self.ID = ID
        self.online = online
        self.location = location
    def moveBot(self, newLocation):
        if not self.online:
            print(f"Robot {self.ID} is offline and will not move.")
            return
        print(f"Robot{self.ID} is moving from {self.location} to {newLocation}.")
        self.location = newLocation
    def changeStatus(self):
        self.online = not self.online
        if self.online == True:
            currentState = "online"
        else:
            currentState = "offline"
        print(f"Robot{self.ID} is now {currentState}")
    def __str__(self):
        if self.online:
            state = "online"
        else:
            state = "offline"
        return f"Robot ID: {self.ID} | Robot Status: {state} | Robot Location: {self.location}"
        
robot1 = Robot(ID = 101, location = "A3")
print(robot1)
robot1.moveBot("B5")
print(robot1)
robot1.changeStatus()
print(robot1)
