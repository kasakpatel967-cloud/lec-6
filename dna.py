import csv
import sys


def main():

    # Check command-line arguments
    if len(sys.argv) != 3:
        print("Usage: python dna.py data.csv sequence.txt")
        sys.exit(1)

    # Read CSV file into memory
    database = []

    with open(sys.argv[1], "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            database.append(row)

        strs = reader.fieldnames[1:]

    # Read DNA sequence file
    with open(sys.argv[2], "r") as file:
        sequence = file.read()

    # Find longest match for each STR
    str_counts = {}

    for str_seq in strs:
        str_counts[str_seq] = longest_match(sequence, str_seq)

    # Compare against database
    for person in database:

        match = True

        for str_seq in strs:

            if int(person[str_seq]) != str_counts[str_seq]:
                match = False
                break

        if match:
            print(person["name"])
            return

    print("No match")


def longest_match(sequence, subsequence):
    """Returns longest run of subsequence in sequence."""

    longest_run = 0
    subsequence_length = len(subsequence)
    sequence_length = len(sequence)

    for i in range(sequence_length):

        count = 0

        while True:

            start = i + count * subsequence_length
            end = start + subsequence_length

            if sequence[start:end] == subsequence:
                count += 1
            else:
                break

        longest_run = max(longest_run, count)

    return longest_run


main()
