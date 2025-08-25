# File Read & Write Challenge
# Open the input file (read mode) and output file (write mode)
with open("input.txt", "r") as infile, open("output.txt", "w") as outfile:
    # Read each line, modify it, and write to new file
    for line in infile:
        modified_line = line.upper()   # Example modification: convert to uppercase
        outfile.write(modified_line)

print("File has been read and modified content written to output.txt")
