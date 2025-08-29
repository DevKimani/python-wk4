import os


def get_valid_filename(prompt):
    """Get a valid filename from user with path validation."""
    while True:
        filename = input(prompt)
        if os.path.exists(filename):
            return filename
        print(f"Error: The file '{filename}' does not exist.")


def modify_content(content, modification_type='upper'):
    """Modify content based on selected modification type."""
    modifications = {
        'upper': content.upper(),
        'lower': content.lower(),
        'reverse': content[::-1],
        'lines_numbered': '\n'.join(f"{i+1}. {line}"
                                    for i, line in enumerate(content.splitlines()))
    }
    return modifications.get(modification_type, content)


def get_modification_choice():
    """Get user's choice of modification type."""
    print("\nAvailable modifications:")
    print("1. Convert to uppercase")
    print("2. Convert to lowercase")
    print("3. Reverse text")
    print("4. Add line numbers")

    choices = {'1': 'upper', '2': 'lower',
               '3': 'reverse', '4': 'lines_numbered'}
    while True:
        choice = input("\nEnter modification number (1-4): ")
        if choice in choices:
            return choices[choice]
        print("Invalid choice. Please select 1-4.")


def read_and_modify_file():
    """Main function to handle file operations."""
    try:
        # Get valid input filename
        input_filename = get_valid_filename("Enter the filename to read: ")

        # Read the file content
        with open(input_filename, 'r', encoding='utf-8') as file:
            content = file.read()

        # Get modification choice and modify content
        mod_type = get_modification_choice()
        modified_content = modify_content(content, mod_type)

        # Create output filename
        base, ext = os.path.splitext(input_filename)
        output_filename = f"{base}_{mod_type}{ext}"

        # Write modified content to new file
        with open(output_filename, 'w', encoding='utf-8') as file:
            file.write(modified_content)

        print(f"\nSuccess! Modified content written to '{output_filename}'")
        print(f"Original file size: {os.path.getsize(input_filename)} bytes")
        print(f"Modified file size: {os.path.getsize(output_filename)} bytes")

    except PermissionError:
        print(f"Error: Permission denied accessing '{input_filename}'")
    except IOError as e:
        print(f"Error: An I/O error occurred: {str(e)}")
    except Exception as e:
        print(f"Error: An unexpected error occurred: {str(e)}")


if __name__ == "__main__":
    read_and_modify_file()
