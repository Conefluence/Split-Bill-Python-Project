## Bill Split Calculator
import time
print("Input nuke to completely rest the program")
def is_nuke(text):
    return text.strip().casefold() == "nuke"


while True:
    names = []
    percentages = {}
    restart = False

    while True:
        total_text = input("Total Bill: ")
        if is_nuke(total_text):
            restart = True
            break
        try:
            total = float(total_text)
            if total > 0:
                break
            print("The bill must be more than 0")
        except ValueError:
            print("Please enter a number")

    if restart:
        print("Restarting.") ## When nuking while entering a number
        time.sleep(0.5)
        print("Restarting..")
        time.sleep(0.5)
        print("Restarting...")
        time.sleep(0.5)
        print("Nuke Succesful, New Bill Generated")
        continue

    print("Type each person's name. Please type 'done' when finished.")
    while True:
        name = input("Name: ").strip()
        if is_nuke(name):
            restart = True
            break
        if name == "":
            print("Please enter a name")
        elif name.casefold() == "done":
            if len(names) == 0:
                print("Please add at least one name")
            else:
                break
        elif any(name.casefold() == existing.casefold() for existing in names):
            print("That name is already on the list. Please proceed with name_num if needed.")
        else:
            names.append(name)

    if restart:
        print("Restarting.") ## When nuking while inputting names
        time.sleep(0.5)
        print("Restarting..")
        time.sleep(0.5)
        print("Restarting...")
        time.sleep(0.5)
        print("Nuke Succesful, New Bill Generated")
        continue

    while True:
        percentages = {}

        for person in names:
            while True:
                percent_text = input(f"What percentage does {person} pay? ")
                if is_nuke(percent_text):
                    restart = True
                    break
                try:
                    percent = float(percent_text)
                    if 0 <= percent <= 100:
                        percentages[person] = percent
                        break
                    print("Enter a percentage from 0 to 100.")
                except ValueError:
                    print("Please enter a number.")

            if restart:
                break

        if restart:
            break
        if round(sum(percentages.values()), 2) == 100:
            break

        print("The percentages need to add up to 100%. Please try again.")

    if restart:
        print("Restarting.") ## If u nuke when inputting percentage
        time.sleep(0.5)
        print("Restarting..")
        time.sleep(0.5)
        print("Restarting...")
        time.sleep(0.5)
        print("Nuke Succesful, New Bill Generated")
        continue

    print("\nEach person should pay:")
    for person in names:
        amount = total * percentages[person] / 100
        print(person, "pays", round(amount, 2))
    break
else:
    print("Ge tout")