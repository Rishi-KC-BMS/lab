#Pesudo Code

#Reflex Based

"""
BEGIN

    Initialize Room A and Room B
    INPUT status of both rooms
    INPUT currentLocation

    WHILE TRUE DO

        IF status[currentLocation] = "Dirty" THEN
            PRINT "Suck"
            status[currentLocation] ← "Clean"

        ELSE IF currentLocation = 'A' THEN
            PRINT "Move Right"
            currentLocation ← 'B'

        ELSE
            PRINT "Move Left"
            currentLocation ← 'A'

        END IF

    END WHILE

END
"""

#Goal Based
"""
BEGIN

    Initialize Room A and Room B
    INPUT status of both rooms
    INPUT currentLocation

    WHILE status['A'] = "Dirty" OR status['B'] = "Dirty" DO

        IF status[currentLocation] = "Dirty" THEN
            PRINT "Suck"
            status[currentLocation] ← "Clean"

        ELSE IF currentLocation = 'A' THEN
            PRINT "Move Right"
            currentLocation ← 'B'

        ELSE
            PRINT "Move Left"
            currentLocation ← 'A'

        END IF

    END WHILE

    PRINT "Goal Achieved: Both rooms are clean"

END
"""

#Actual Code

#Reflex Based

def SimpleReflex_VacuumCleaner(location,status):
 if status=="Dirty":
    return "Suck"
 if location=="A":
     return "Move right"
 else:
    return "Move left"
rooms={"A":"Dirty","B":"Dirty"}
location="A"
print("Initial Environment:",rooms)
print("Initial location:",location)
for i in range(6):
    status=rooms[location]
    action=SimpleReflex_VacuumCleaner(location,status)
    print("Location:",location,"|Status:",status,"|Action:",action)
    if action=="Suck":
        rooms[location]="Clean"
    elif action=="Move right":
        location="B"
    elif action=="Move left":
        location="A"
print("Final Environment:",rooms)

# Output
# Initial Environment: {'A': 'Dirty', 'B': 'Dirty'}
# Initial location: A
# Location: A |Status: Dirty |Action: Suck
# Location: A |Status: Clean |Action: Move right
# Location: B |Status: Dirty |Action: Suck
# Location: B |Status: Clean |Action: Move left
# Location: A |Status: Clean |Action: Move right
# Location: B |Status: Clean |Action: Move left
# Final Environment: {'A': 'Clean', 'B': 'Clean'}


# Goal Based 

def goal_based_agent(state):

    if state["A"] == "Dirty":

        if location == "A":
            return "Suck"
        else:
            return "Move Right"

    elif state["B"] == "Dirty":

        if location == "B":
            return "Suck"
        else:
            return "Move Left"

    else:
        return "Stop"
rooms = {
    "A": "Dirty",
    "B": "Dirty"
}
location = "A"
print("Initial Environment:",rooms)
print("Initial location:",location)
for i in range(6):

    state = rooms

    action = goal_based_agent(state)

    print("Location:", location,
          "| Status:", rooms[location],
          "| Action:", action)

    if action == "Suck":
        rooms[location] = "Clean"

    elif action == "Move Right":
        location = "B"

    elif action == "Move Left":
        location = "A"

    elif action == "Stop":
        break


# Output
# Initial Environment: {'A': 'Dirty', 'B': 'Dirty'}
# Initial location: A
# Location: A | Status: Dirty | Action: Suck
# Location: A | Status: Clean | Action: Move Left
# Location: A | Status: Clean | Action: Move Left
# Location: A | Status: Clean | Action: Move Left
# Location: A | Status: Clean | Action: Move Left
# Location: A | Status: Clean | Action: Move Left