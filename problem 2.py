def tower_of_hanoi(n, source, target, auxiliary):

    if n == 1:
        print(f"Move disk 1 from {source} to {target}")
        return

    tower_of_hanoi(n - 1, source, auxiliary, target)
    print(f"Move disk {n} from {source} to {target}")
    tower_of_hanoi(n - 1, auxiliary, target, source)


def get_positive_integer(prompt):
    while True:
        try:

            value = int(input(prompt))
            if value <= 0:
                print("Please enter a positive integer.")
            else:
                return value
        except ValueError:
            print("Invalid input. Please enter an integer.")


n = get_positive_integer("Enter the number of disks: ")
tower_of_hanoi(n, 'A', 'C', 'B')