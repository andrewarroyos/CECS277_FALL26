# Group 16
# Andrew Arroyos
# Michael Sena
# Date: 11/18/2026
# Lab 12 - Decorator Pattern - Thanksgiving Dinner
# The user picks a paper plate and then loads it up with food from the
# buffet. Each food item decorates the plate, using up some of its area and
# weight capacity. If the plate runs out of space or strength, the food spills
# on the floor and the game ends. Otherwise the user can quit and see how much
# room was left on their plate.

import check_input
from small_plate import SmallPlate
from large_plate import LargePlate
from turkey import Turkey
from stuffing import Stuffing
from potatoes import Potatoes
from green_beans import GreenBeans
from pie import Pie


def examine_plate(p):
    """
    Displays the plate's description, then either a hint about how much more
    food it can hold, or a failure message if it has gone over a limit.
    Args:
        p (Plate): the plate to examine.
    Returns:
        True if the plate failed (area or weight <= 0), False otherwise.
    """
    print(p.description())

    # check for failures first - the plate can't hold anything more
    if p.weight() <= 0:
        print("Your plate isn't strong enough for this much food! It buckles and your food falls to the floor.")
        return True
    if p.area() <= 0:
        print("Your plate isn't big enough for this much food! Your food spills over the edge.")
        return True

    # hint for the remaining weight capacity
    if p.weight() <= 6:
        print("Sturdiness: Bending")
    elif p.weight() <= 12:
        print("Sturdiness: Weak")
    else:
        print("Sturdiness: Strong")

    # hint for the remaining area
    if p.area() <= 20:
        print("Space available: A tiny bit")
    elif p.area() <= 40:
        print("Space available: Some")
    else:
        print("Space available: Plenty")
    return False


def main():
    """
    Runs the Thanksgiving Dinner game: choose a plate, then repeatedly add
    food until the user quits or the plate fails.
    """
    print("- Thanksgiving Dinner -")
    print("Serve yourself as much food as you like from the buffet, but make sure")
    print("that your plate will hold without spilling everywhere!")

    # choose the base (undecorated) plate
    print("Choose a plate:")
    print("1. Small Sturdy Plate")
    print("2. Large Flimsy Plate")
    if check_input.get_int_range("", 1, 2) == 1:
        plate = SmallPlate()
    else:
        plate = LargePlate()

    failed = False
    choice = 0
    while not failed and choice != 6:
        print("1. Turkey")
        print("2. Stuffing")
        print("3. Potatoes")
        print("4. Green Beans")
        print("5. Pie")
        print("6. Quit")
        choice = check_input.get_int_range("", 1, 6)

        # wrap the current plate in a new food decorator
        if choice == 1:
            plate = Turkey(plate)
        elif choice == 2:
            plate = Stuffing(plate)
        elif choice == 3:
            plate = Potatoes(plate)
        elif choice == 4:
            plate = GreenBeans(plate)
        elif choice == 5:
            plate = Pie(plate)

        # show the updated plate and see if it held up
        if choice != 6:
            failed = examine_plate(plate)

    # the user quit with their plate intact - show the final results
    if not failed:
        print(plate.description())
        print("Good job! You made it to the table with " + str(plate.count()) + " items.")
        print("There was still " + str(plate.area()) + " square inches left on your plate.")
        print("Your plate could have held " + str(plate.weight()) + " more ounces of food.")
        print("Don't worry, you can always go back for more. Happy Thanksgiving!")


main()
