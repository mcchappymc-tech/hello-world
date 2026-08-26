# THE TRIAL TO DC: Zombie Survival

# 1. Setting up our survival stats (Variables)
party = ["Mike", "Sarah", "Jack the dog"]
health = 100
food = 10
miles_to_dc = 500

print("Welcome to THE TRIAL TO DC.")
print("Your survival party: " + str(party))
print("You are " + str(miles_to_dc) + " miles from the safe zone in Washington D.C.")

# 2. The Scenario
print("\n--- DAY 1 ---")
print("You are scavenging in an abandoned gas station when you hear groaning outside.")
print("A small group of zombies is blocking your vehicle.")
print("Option A: Fight your way to the car.")
print("Option B: Sneak out the back and leave some supplies behind.")

# 3. Making a choice (For now, we will set the choice manually to test it)
choice = "A"
print("\nYou chose: " + choice)

# 4. The Game Logic (If/Else)
if choice == "A":
    health = health - 30
    miles_to_dc = miles_to_dc - 50
    print("Result: You fought them off, but took some bites! You hit the road and made good time.")
elif choice == "B":
    food = food - 3
    miles_to_dc = miles_to_dc - 20
    print("Result: You escaped safely out the back, but dropped some food and lost time.")
else:
    print("Result: You froze in panic. Game Over.")

# 5. Status Update
print("\n--- CURRENT STATUS ---")
print("Health: " + str(health))
print("Food: " + str(food))
print("Miles remaining: " + str(miles_to_dc))
