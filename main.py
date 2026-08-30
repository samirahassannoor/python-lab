from utils import square, is_even, celsius_to_fahrenheit, greet


def main():
    number = float(input("Enter a number: "))

    print("Square:", square(number))

    if is_even(number):
        print("Number is even.")
    else:
        print("Number is odd.")

    print("Fahrenheit:", celsius_to_fahrenheit(number))

    name = input("Enter your name: ")
    print(greet(name))


if __name__ == "__main__":
    main()
