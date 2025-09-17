def modify_content(text):
    """
    Example modification: make text uppercase.
    You can change this function to do any modification you like.
    """
    return text.upper()

def main():
    try:
        # Ask user for the input filename
        filename = input("Enter the filename to read: ")

        # Open and read file safely
        with open(filename, "r") as infile:
            content = infile.read()

        # Modify the content
        modified_content = modify_content(content)

        # Write modified content into a new file
        new_filename = "modified_" + filename
        with open(new_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f"✅ File modified successfully! Saved as: {new_filename}")

    except FileNotFoundError:
        print("❌ Error: The file was not found. Please check the filename and try again.")
    except PermissionError:
        print("❌ Error: You don’t have permission to read/write this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
