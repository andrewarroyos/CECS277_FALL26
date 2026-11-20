# Group 16
# Michael Sena
# Andrew Arroyos
# Lab Assignment 10 - This program represents a space station meltdown where the user must continously repair the failing
# systems on board a damaged sapce station until help arrives. user wins if they survive 10 turns without any of the
# systems failing , otherwise they lose 

from reactor import Reactor
from cooling import Cooling
from lifesupport import LifeSupport
from shields import Shields
import check_input

def display_station_stats(ls, sh):
    """
    displays the stations current power temp, oxygen and shield levels and tells you with levels are critical
    """
    reactor = Reactor()
    
    print (f"Reactor Power Level: {reactor.power}%")
    print (f"Reactor Temperature: {reactor.temperature}%")
    print (f"Life Support: {ls.oxygen}%")
    print (f"Shields: {sh.shields}%")

    #display warnings when systems are near failure
    if reactor.power <= 20:
        print("Reactor's power level is low!")
    if reactor.temperature >= 80:
        print("Reactor temperature is high! Repair cooling!")
    if ls.oxygen <= 20:
        print("Oxygen is low!")
    if sh.shields <= 20:
        print("Shields are low! Repair the station's shields!")

def check_failure(ls, sh):
    """
    checks if any station system has failed and if it has then displays a failure message and
    returns True if one fails. otherwise it returns False.
    """
    #access the shared Reactor using the Singleton pattern
    reactor = Reactor()

    #check each system for critical failure
    if reactor.temperature >= 100:
        print("The reactor has overheated! The station has been destroyed.")
        return True
    if ls.oxygen <= 0:
        print("Life support has failed! The station has run out of oxygen.")
        return True
    if sh.shields <= 0:
        print("The shields have failed! The station was destroyed by meteors.")
        return True
    
    # No systems have failed so the game continues
    return False

def main():
    """
    runs the space station meltdown program, player needs to maintain the stations systems
    for 10 turns until help arrives, otherwise they lose
    """

    # Create the stations systems
    reactor = Reactor()
    cooling = Cooling()
    ls = LifeSupport()
    sh = Shields()

    print("-Space Station Meltdown-")
    print("Chief Engineer's Report: The station is being")
    print("bombarded by meteors, systems are critical.")
    print("A rescue crew is on the way, but it will")
    print("take them hours to get here.")
    print("I must simuletaneously maintain life")
    print("support, shields, and the reactor's")
    print("temperature until they arrive.")

    for turn in range(10):

        #keep prompting until the player completes a valid action
        while True:
            print(f"\nTime until repair crews arrive: {10 - turn} hours.")
            display_station_stats(ls, sh)

            print("\nRepair Stations:")
            print("1. Generate Power")
            print("2. Repair Shields")
            print("3. Repair Life Support")
            print("4. Repair Cooling System")

            choice = check_input.get_int_range("> ", 1, 4)

            if choice == 1:
                reactor.generate_power()
                break
            elif choice == 2:
                result = sh.repair()
            
            elif choice == 3:
                result = ls.repair()
            
            elif choice == 4:
                result = cooling.repair()
            
            print(result)

            # an unsuccessful repair does not use up a turn
            if result != "Insufficient reactor power!":
                break
        
        #apply the damage and resource consumption after each turn
        sh.damage(10)
        ls.consume(10)
        reactor.consume_power(5)
        reactor.heat(5)

        # end the game immediately if a system has failed
        if check_failure(ls, sh):
            return
    #only reached if all 10 turns were completed successfully
    print("\nThe rescue crew has arrived!")
    print("You have survived the station meltdown.")

main()