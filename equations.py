import math
import cmath


def solve_quadratic(a, b, c):

    if a == 0:
        print("Error: This is not a quadratic equation.")
        return

    discriminant = b**2 - 4*a*c

    print("Discriminant:", discriminant)

    if discriminant > 0:
        print("Two distinct real roots.")

        x1 = (-b + math.sqrt(discriminant)) / (2*a)
        x2 = (-b - math.sqrt(discriminant)) / (2*a)

        print("Root 1:", x1)
        print("Root 2:", x2)

    elif discriminant == 0:
        print("One repeated real root.")

        x = -b / (2*a)

        print("Root:", x)

    else:
        print("Two complex roots.")

        x1 = (-b + cmath.sqrt(discriminant)) / (2*a)
        x2 = (-b - cmath.sqrt(discriminant)) / (2*a)

        print("Root 1:", x1)
        print("Root 2:", x2)


# Test the function
solve_quadratic(1, -5, 6)