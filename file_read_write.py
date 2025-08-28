def main():
    # Ask the user for input file name
    input_file = input("Enter the filename to read: ")
    output_file = "modified_" + input_file

    try:
        # Open the input file for reading
        with open(input_file, "r") as infile:
            content = infile.read()

        # Modify the content (for example: convert to uppercase)
        modified_content = content.upper()

        # Write the modified content to a new file
        with open(output_file, "w") as outfile:
            outfile.write(modified_content)

        print(f"Modified content has been written to {output_file}")

    except FileNotFoundError:
        print("Error: The file does not exist.")
    except PermissionError:
        print("Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
