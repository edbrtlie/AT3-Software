import time
import random

start_time = None

print_delay = True

current_room = None

boss_defeated = False

inventory = {} #creates the empty inv
found_crowbar = False
found_gun = False
found_humanity_serum = False
found_gun_ammo = False
found_key = False

health = 100
food = 100
water = 100

def retry():
    print("Would you like to restart the game? (yes/no)")
    restart = input("> ").lower().strip()
    if restart == "yes":
        reset_stat()
    elif restart == "no":
        exit()
    else:
        print("Invalid choice. Please try again.")
        retry()

def reset_stat():
    global health, food, water
    #resets the health, food, and water variables
    health = 100
    food = 100
    water = 100
    inventory.clear()
    intro()

def status_stats():
    global health, water, food
    if water <= 0:
        print("You have died from dehydration. (Neutral ending 1)")
        retry()
    elif food <= 0:
        print ("You have died from starvation. (Neutral ending 2)")
        retry()
    elif health <= 0:
        print("Zombies have gotten the best of you. Unfortunately, they showed no mercy. (Neutral ending 3)")
        retry()

def use_item(item):
    global food, water, health, inventory
    if item in inventory and inventory[item] > 0:
        if item == "food":
            food += 15  #heal hunger
            print("You eat the food and feel less hungry.")
        elif item == "water":
            water += 15  #quench thirst
            print("You drink the water and feel less thirsty.")
        elif item == "water bottle":
            water += 15  #quench thirst
            print("You drink the water and feel less thirsty.")
        elif item == "bandages":
            health += 15  #heal health
            print("You use a bandage and feel better.")
        
        inventory[item] -= 1  #decrease item count
        if inventory[item] == 0:
            del inventory[item]  #remove item if count is 0
    else:
        print("You don't have that item.")

def check_inventory():
    if inventory:
        print("Your inventory:")
        for item, quantity in inventory.items(): #allows for the items to be stackable
            print(f"- {item} x{quantity}")
        use_choice = input("Would you like to use an item? (yes/no) ").lower().strip()
        if use_choice == "yes":
            item_to_use = input("Which item would you like to use? ").lower().strip()
            use_item(item_to_use)
    else:
        print("Your inventory is empty.")

def inventory_add(item):
    if item in inventory:
        inventory[item] += 1  # Increment quantity if item exists
    else:
        inventory[item] = 1  # Add item to inventory with count 1
        print(f"You found {item}.")

def status():
    print("Current Status:")
    print(f"Health: {health}")
    print(f"Food: {food}")
    print(f"Water: {water}")

def main():
    print("~~~Apocalypse Rising~~~")
    print(" ")
    print("        -PLAY-         ")
    print(" ")
    print("        -HELP-         ")
    print(" ")
    print("        -INFO-         ")
    print(" ")
    print("       -OPTIONS-       ")
    print(" ")
    maininput()

def maininput():
        choice = input("> ").lower().strip()
        if choice == "play":
            global start_time
            start_time = time.time() #starts the stopwatch 
            intro()
        elif choice == "help":
            help()
        elif choice == "info":
            info()
        elif choice == "options":
            options()
        else:
            print("Invalid choice, Please try again.")
            maininput()

def intro():
    print("You wake up after a deep slumber.")
    time.sleep(1 if print_delay else 0)
    print('"Where am I?" you think to yourself')
    time.sleep(1 if print_delay else 0)
    print("You find yourself inside a cryo chamber, having slept for over 1000 years.")
    time.sleep(1 if print_delay else 0)
    print("Having not moved for that long, you find yourself eager to explore.")
    time.sleep(1 if print_delay else 0)
    print("What do you end up doing?")
    time.sleep(1 if print_delay else 0)
    print("1. Go outside")
    print("2. Look around the building")
    introchoice()

def introchoice():
    choice = input("> ").lower().strip()
    if choice == "1":
        outside()
    elif choice == "go outside":
        outside()
    elif choice == "2":
        lab_room1()
    elif choice == "look around":
        lab_room1()
    elif choice == "look around the building":
        lab_room1()
    elif choice == "inv":
        check_inventory()
        introchoice()
    elif choice == "status":
        status()
        introchoice()
    else:
        print("Invalid choice. Please try again.")
        introchoice()

def outside():
    zombie = random.randint(1, 5)  #20% chance
    if zombie == 1:
        zombie_encounter()

    global current_room
    current_room = "outside"
    print("You find yourself in an unpopulated city.")
    time.sleep(1 if print_delay else 0)
    print("It seems like the civillians all turned into hostile zombies.")
    time.sleep(1 if print_delay else 0)
    print("You see a horde ahead of you but they seem to not notice you.")
    time.sleep(1 if print_delay else 0)
    print("There are plenty of broken down cars and abandoned building to search for supplies.")
    time.sleep(1 if print_delay else 0)
    print("What do you want to do now?")
    time.sleep(1 if print_delay else 0)
    print("1. Search")
    time.sleep(1 if print_delay else 0)
    print("2. Go back")
    time.sleep(1 if print_delay else 0)
    outsidechoice()


def outsidechoice():
    choice = input("> ").lower().strip()
    if choice == "search":
        search()
    elif choice == "go back":
        lab_room1()
    elif choice == "1":
        search()
    elif choice == "2":
        lab_room1()
    elif choice == "inv":
        check_inventory()
        outsidechoice()
    elif choice == "status":
        status()
        outsidechoice()
    else:
        print("Invalid choice. Please try again.")
        outsidechoice()

def search():
    global found_crowbar, found_gun, found_humanity_serum, found_gun_ammo, food, water, health
    print("Searching...")
    time.sleep(1 if print_delay else 0)
    chance = random.randint(1, 100)  #rolls a number from 1-100
    item = None  #initialises the item to start with nothing to begin with
    #checks for rare items first
    if chance <= 1 and not found_humanity_serum: #1% chance to drop
        item = "Humanity Serum"
        found_humanity_serum = True
    elif chance <= 5 and not found_gun: #5% chance to drop
        item = "Gun"
        found_gun = True
    elif chance <= 15 and not found_crowbar: #15% chance to drop
        item = "Crowbar"
        found_crowbar = True
    elif chance <= 25 and not found_gun_ammo: #25% chance to drop
        item = "Gun ammo"
        found_gun_ammo = True
    if not item: # checks for common items if no item found yet
        if chance <= 50: #common items have a 50% chance to drop
            item = random.choice(["water bottle", "food", "bandages"])
    if item: 
        inventory_add(item)
    else:
        print("You've searched and found nothing.")
        outside()

    if random.random() < 0.5: #rolls a random integer up to 1
       #if its below 0.5, then your food depletes by 10
       if food > 10: #ensures that the food levels wont go into the negatives
          food -= 10
          print("Searching made you hungry.")
          outside()
       else:
           food = 0
           status_stats()
           outside()
    else:
        #if its above 0.5, then your water depletes by 10
        if water > 10: #ensures that the water levels wont go into the negatives
           water -= 10 
           print("Searching made you thirsty.")
           outside()
        else:
            water = 0
            status_stats()
            outside()

    outsidechoice() 
    status()
    status_stats()

def lab_room1():
    zombie = random.randint(1, 10)  #10% chance
    if zombie == 1:
        zombie_encounter()

    global current_room
    current_room = "lab_room1"
    print("You find more cryo chamber similar to the ones you woke up in.")
    time.sleep(1 if print_delay else 0)
    print("They are either all either empty or have zombies trapped inside them.")
    time.sleep(1 if print_delay else 0)
    print("What do you want to do now?")
    time.sleep(1 if print_delay else 0)
    print("1. Go outside")
    time.sleep(1 if print_delay else 0)
    print("2. Explore more")
    lab_room1choice()

def lab_room1choice():
    choice = input("> ").lower().strip()
    if choice == "1":
        outside()
    elif choice == "go outside":
        outside()
    elif choice == "2":
        lab_room2()
    elif choice == "explore more":
        lab_room2()
    elif choice == "inv":
        check_inventory()
        lab_room1choice()
    elif choice == "status":
        status()
        lab_room1choice()
    else:
        print("Invalid choice. Please try again.")
        lab_room1choice()
    
def lab_room2():
    zombie = random.randint(1, 10)  #10% chance
    if zombie == 1:
        zombie_encounter()

    global current_room
    current_room = "lab_room2"
    print("You enter a an empty room.")
    time.sleep(1 if print_delay else 0)
    print("Theres nothing inside but a big red button in the middle of the room")
    time.sleep(1 if print_delay else 0)
    print("Do you press the button?")
    time.sleep(1 if print_delay else 0)
    print("1. Yes")
    time.sleep(1 if print_delay else 0)
    print("2. No")
    lab_room2choice()

def lab_room2choice():
    choice = input("> ").lower().strip()
    if choice == "1":
        print("The button was a key to release all failed experiments.")
        time.sleep(1 if print_delay else 0)
        print("There are now an unfathomable amount of zombies roaming around.")
        time.sleep(1 if print_delay else 0)
        print("Restoration for humanity is now completely lost. (Bad ending 4)")
        retry()
    elif choice == "yes":
        print("The button was a key to release all failed experiments.")
        time.sleep(1 if print_delay else 0)
        print("There are now an unfathomable amount of zombies roaming around.")
        time.sleep(1 if print_delay else 0)
        print("Restoration for humanity is now completely lost. (Bad ending 4)")
        retry()
    elif choice == "2":
        explore_choice()
    elif choice == "no":
        explore_choice()
    elif choice == "inv":
        check_inventory()
        lab_room2choice()
    elif choice == "status":
        status()
        lab_room2choice()
    else:
        print("Invalid choice. Please try again.")
        lab_room2choice()
    
def explore_choice():
    print("What do you want to do now?")
    time.sleep(1 if print_delay else 0)
    print("1. Go outside")
    time.sleep(1 if print_delay else 0)
    print("2. Explore more")
    choice_explore_choice()

def choice_explore_choice():
    choice = input("> ").lower().strip()
    if choice == "1":
        outside()
    elif choice == "2":
        lab_room3()
    elif choice == "inv":
        check_inventory()
        choice_explore_choice()
    elif choice == "status":
        status()
        choice_explore_choice()
    else:
        print("Invalid choice. Please try again.")

def lab_room3():
    zombie = random.randint(1, 10)  #10% chance
    if zombie == 1:
        zombie_encounter()

    global current_room
    current_room = "lab_room3"
    print("You enter a room with a mysterious keyhole.")
    time.sleep(1 if print_delay else 0)
    print('You think to yourself, "this must be the solution in solving humanity!".')
    time.sleep(1 if print_delay else 0)
    print("What do you do now?")
    print("1. Go outside")
    time.sleep(1 if print_delay else 0)
    print("2. Explore more")
    time.sleep(1 if print_delay else 0)
    print("3. Use key")
    lab_room3choice()

def lab_room3choice():
    choice = input("> ").lower().strip()
    if choice == "1":
        outside()
    elif choice == "go outside":
        outside()
    elif choice == "2":
        lab_room4()
    elif choice == "explore more":
        lab_room4()
    elif choice == "3":
        use_key()
    elif choice == "use key":
        use_key()
    elif choice == "inv":
        check_inventory()
        lab_room3choice()
    elif choice == "status":
        status()
        lab_room3choice()
    else:
        print("Invalid choice. Please try again.")
        lab_room3choice()

def use_key():
    if "key" in inventory:
        print("You insert the key into the keyhole.")
        time.sleep(1 if print_delay else 0)
        print("At first, you notice nothing happens, afterwards, you take a glimpse outside, seeing nature and zombies being restored back.")
        win()
        del inventory["key"]  #removes the key from inventory after use
    else:
        print("You don't have a key to use.")
        lab_room3choice()

def lab_room4():
    global boss_defeated
    if boss_defeated:
        print("You enter the room, but it's empty now. The mutant has been defeated.")
        time.sleep(1 if print_delay else 0)
        print("There's nothing else here.")
        lab_room3()

    zombie = random.randint(1, 10)  #10% chance
    if zombie == 1:
        zombie_encounter()

    global current_room
    current_room = "lab_room4"
    print("You enter a room with a giant mutant zombie.")
    time.sleep(1 if print_delay else 0)
    print("It seems like there's no way to defeat him without any type of weapon.")
    time.sleep(1 if print_delay else 0)
    print("Do you want to fight the mutant?")
    time.sleep(1 if print_delay else 0)
    print("1. Yes")
    time.sleep(1 if print_delay else 0)
    print("2. No")
    lab_room4choice()


def lab_room4choice():
    choice = input("> ").lower().strip()
    if choice == "1":
        boss_fight()
    elif choice == "yes":
        boss_fight()
    elif choice == "2":
        explore_choice2()
    elif choice == "no":
        explore_choice2()
    elif choice == "inv":
        check_inventory()
        lab_room4choice()
    elif choice == "status":
        status()
        lab_room4choice()
    else:
        print("Invalid choice. Please try again.")
        lab_room4choice()

def explore_choice2():
    print("There's no where else to go. The lab reached a dead end.")
    time.sleep(1 if print_delay else 0)
    print("Go outside?")
    time.sleep(1 if print_delay else 0)
    print("1. Yes")
    time.sleep(1 if print_delay else 0)
    print("2. No")
    choice2_explore_choice()

def choice2_explore_choice():
    choice = input("> ").lower().strip()
    if choice == "1":
        outside()
    elif choice == "yes":
        outside()
    elif choice == "2":
        lab_room3()
    elif choice == "no":
        lab_room3()
    elif choice == "inv":
        check_inventory()
        choice2_explore_choice()
    elif choice == "status":
        status()
        choice2_explore_choice()
    else:
        print("Invalid choice. Please try again.")
        choice2_explore_choice()

def boss_fight():
    global inventory, health, boss_defeated
    print("You enter a battle with the mutant.")
    time.sleep(1 if print_delay else 0)
    weapons_available = []
    if "Crowbar" in inventory:
        weapons_available.append("Crowbar")
    if "Gun" in inventory and "Gun ammo" in inventory and inventory["Gun ammo"] > 0: #gun requires gun ammo to shoot
        weapons_available.append("Gun")
    if "Humanity Serum" in inventory:
        weapons_available.append("Humanity Serum")
    if weapons_available:
        print("You have the following weapons:")
        for weapon in weapons_available:
            print(f"- {weapon}")
        print("Which weapon do you want to use?")
        weapon_choice = input("> ").lower().strip()
        if weapon_choice == "gun":
            if "Gun ammo" in inventory and inventory["Gun ammo"] > 0:
                print("You fire the gun at the mutant.")
                inventory["Gun ammo"] -= 1  #decrease ammo count
                gunchance = random.randint(1,2)
                if gunchance == 1:
                   print("The bullet struck the mutant in a critical area. The mutant fell down in one shot.")
                   boss_defeated = True
                   zombie_defeat()
                elif gunchance == 2:
                   print("You were unsuccessful in killing the mutant. He strikes you down")
                   retry()
                   status_stats()
            else:
                print("You don't have enough ammo to use the gun!")
                boss_fight() 
        elif weapon_choice == "crowbar":
            print("You swing the crowbar at the mutant.")
            gunchance = random.randint(1,4)
            if gunchance <= 2:
                print("The crowbar was sufficient in defeating the mutant.")
                boss_defeated = True
                zombie_defeat()
            else:
                print("You were unsuccessful in killing the mutant. He strikes you down")
                retry()
                status_stats()
        elif weapon_choice == "humanity serum":
            print("You inject the humanity serum into the mutant")
            print("The mutant loses his control. He swiftly turns back to human.")
            boss_defeated = True
            zombie_defeat()
        else:
            print("Invalid weapon choice.")
            boss_fight()
    else:
        print("You have no weapons to fight the mutant.")
        print("The mutant strikes you down in one felt sweep.")
        print("You died. (Neutral ending 3)")
        retry()

def zombie_defeat():
    global found_key
    print("You have defeated the mutant.")
    time.sleep(1 if print_delay else 0)
    print("The mutant hs dropped a key.")
    item = "key"
    found_key = True
    inventory_add(item)
    time.sleep(1 if print_delay else 0)
    print("What do you want to do now?")
    time.sleep(1 if print_delay else 0)
    print("1. Go outside")
    time.sleep(1 if print_delay else 0)
    print("2. Go back")
    zombie_defeatchoice()

def zombie_defeatchoice():
    choice = input("> ").strip()
    if choice == "1":
        outside()
    elif choice == "go outside":
        outside()
    elif choice == "2":
        lab_room3()
    elif choice == "go back":
        lab_room3()
    elif choice == "inv":
        check_inventory()
        zombie_defeatchoice()
    elif choice == "status":
        status()
        zombie_defeatchoice()
    else:
        print("Invalid choice. Please try again.")
        zombie_defeatchoice()

def win():
    print("You have successfully restored humanity.")
    time.sleep(1 if print_delay else 0)
    print("You have defeated the game. (Good ending 5)")
    time.sleep(1 if print_delay else 0)
    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Congratulations! You completed the game in {elapsed_time:.2f} seconds.")
    time.sleep(1 if print_delay else 0)
    print("Thank you for playing!")
    play_again()

def play_again():
    print("Do you want to play again? (yes/no)")
    choice = input("> ").lower().strip()
    if choice == "yes":
        main()
    elif choice == "no":
        print("That's okay, see you later!")
        exit()
    else:
        print("Invalid choice. Please try again.")
        play_again()


def help():
    print("type 'inv' to go to your inventory")
    print("Type 'status' to check on your health, food, and water levels")
    print("You make your decisions through either numbers or by typing the choice out.")
    time.sleep(1.5)
    main()

def info():
    time.sleep(1)
    print("Welcome to my game!")
    time.sleep(1)
    print("This game is set in a post apocalyptic scenario, where zombies roam around.")
    time.sleep(2)
    print("Your goal is to restore humanity. There are five different endings, with two main endings both resulting in something good or bad happening.")
    time.sleep(2)
    print("There are food, health, and water bars that should be monitored, if even one of them depletes fully, you die.")
    print("Make sure to keep an eye on them!")
    time.sleep(2)
    print("Good luck and have fun!")
    time.sleep(2)
    main()

def options():
    global print_delay 
    delay_choice = input("Would you like to enable print delays? (yes/no): ").lower().strip()
    if delay_choice == "no":
        print_delay = False
        main()
    elif delay_choice == "yes":
        main()
    else:
        print("Invalid choice. Please try again.")
        options()
#gives the user the option to remove print delays in case they want to speedrun

def zombie_encounter():
    print("A zombie has appeared!")
    time.sleep(1 if print_delay else 0)
    fight_zombie()

def fight_zombie():
    global health
    print("You are in battle with the zombie.")
    time.sleep(1 if print_delay else 0)
    weapons_available = ["Crowbar", "Gun"] #100% chance to defeat with any weapon
    if any(weapon in inventory for weapon in weapons_available):
        print("You have weapons available and successfully defeat the zombie.")
        print("You take a moment to catch your breath.")
        return_to_room()
    else:
        print("You have no weapons, so you use your fists.")
        if random.random() < 0.5:
            print("You successfully defeat the zombie with your fists.")
            return_to_room()
        else:
            print("The zombie overpowers you.")
            health -= 20
            status_stats()
            zombie_choice()

def zombie_choice():
    print("What do you do now?")
    time.sleep(1 if print_delay else 0)
    print("1. Fight")
    time.sleep(1 if print_delay else 0)
    print("2. Use bandages")
    zombiechoicesquared()

def zombiechoicesquared():
    choice = input("> ").lower().strip()
    if choice == "1":
        fight_zombie()
    elif choice == "fight":
        fight_zombie()
    elif choice == "2":
        use_item("bandages")
        status_stats()
        zombie_choice()
    elif choice == "use bandages":
        use_item("bandages")
        status_stats()
        zombie_choice()
    elif choice == "status":
        status()
        zombie_choice()
    elif choice == "inventory":
        check_inventory()
        zombie_choice()
    else:
        print("Invalid choice. Please try again.")
        zombiechoicesquared()

def return_to_room():
    if current_room == "outside":
        outside()
    elif current_room == "lab_room1":
        lab_room1()
    elif current_room == "lab_room2":
        lab_room2()
    elif current_room == "lab_room3":
        lab_room3()
    elif current_room == "lab_room4":
        lab_room4()


if __name__ == "__main__":
    main()