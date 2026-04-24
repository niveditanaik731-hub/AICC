# Logic Builder Program
# Assignment Date: 17/02/2026

# Function to apply FizzBuzz logic
def fizzbuzz(n):
    if n % 3 == 0 and n % 5 == 0:
        return "FizzBuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    else:
        return str(n)

# Function to run FizzBuzz from 1 to 50 and count occurrences
def run_fizzbuzz():
    fizz_count = 0
    buzz_count = 0
    fizzbuzz_count = 0

    for i in range(1, 51):
        result = fizzbuzz(i)
        print(result)

        # Count occurrences
        if result == "Fizz":
            fizz_count += 1
        elif result == "Buzz":
            buzz_count += 1
        elif result == "FizzBuzz":
            fizzbuzz_count += 1

    # Print summary
    print("\n--- Summary ---")
    print(f"Fizz occurred {fizz_count} times")
    print(f"Buzz occurred {buzz_count} times")
    print(f"FizzBuzz occurred {fizzbuzz_count} times")

# Run the program
run_fizzbuzz()
