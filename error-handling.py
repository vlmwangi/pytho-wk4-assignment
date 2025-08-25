# Error Handling Lab
filename = input("Enter the filename: ")

try:
    with open(filename, "r") as file:
        print("File opened successfully!")
        content = file.read()
        print("File content:\n", content)
except FileNotFoundError:
    print("The file does not exist.")
except PermissionError:
    print("Unfortunately you don't have permission to view this file.")
except Exception as e:
    print("An unexpected error occurred:", e)
