from math import sqrt


def get_player_pos():
    valid_input = 0
    while not valid_input:
        try:
            print("Enter new coordinates as floats in format \'x,y,z\':")
            list_arg = [float(input()), float(input()), float(input())]
            valid_input = 1
            arg = tuple(list_arg)
            print(f"Got a first tuple: {arg}\n"
                  f"It include: X={arg[0]} Y={arg[1]} Z={arg[2]}\n"
                  "Distance to center: "
                  f"{round(sqrt(arg[0]**2 + arg[1]**2 + arg[2]**2), 4)}")
            return arg
        except Exception:
            print("Invalid syntax")


if __name__ == "__main__":
    print("Get a first set of coordinates")
    player1 = get_player_pos()
    print("\nGet a second set of coordinates")
    player2 = get_player_pos()
    distance = round(sqrt(((player1[0] - player2[0])**2) +
                          ((player1[1] - player2[1])**2) +
                          ((player1[2] - player2[2])**2)), 4)
    print(f"Distance between the 2 sets of coordinates: {distance}")
