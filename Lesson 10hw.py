def sum_numbers_from_file(numbers):
    try:
        with open(numbers, 'r') as file:
            numbers = file.readlines()
            total_sum = sum(int(number.strip()) for number in numbers)
            print(f"The sum of the numbers is: {total_sum}")
    except Exception as e:
        print("An error occurred: {}".format(e))

# Example usage
sum_numbers_from_file(numbers.txt)