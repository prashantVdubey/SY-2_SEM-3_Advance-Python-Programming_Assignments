def process_file(input_filename, output_filename):
    # Step 1: Read all lines safely using a context manager
    with open(input_filename, "r", encoding="utf-8") as infile:
        lines = infile.readlines()

    total_lines = len(lines)
    first_two_lines = lines[:2]  # List slicing to grab index 0 and index 1

    print(f"Total lines in '{input_filename}': {total_lines}")

    # Step 2: Write the extracted lines into the output file
    with open(output_filename, "w", encoding="utf-8") as outfile:
        outfile.write(f"Total Line Count: {total_lines}\n")
        outfile.write("--- First Two Lines ---\n")
        outfile.writelines(first_two_lines)

    print(f"Extracted data saved to '{output_filename}'.")


if __name__ == "__main__":
    # Creating a sample input file so the script runs standalone in the lab
    with open("input.txt", "w", encoding="utf-8") as f:
        f.write("Line 1: Advanced Python Programming\n")
        f.write("Line 2: MIT ADT University, Pune\n")
        f.write("Line 3: Unit 3 File Handling\n")
        f.write("Line 4: End of file.\n")

    process_file("input.txt", "output.txt")
