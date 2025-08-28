# file_rw_error_handling.py

def process_file():
    # Ask user for filename
    filename = input("Enter the filename to read: ")

    try:
        # Try to open and read the file
        with open(filename, "r") as infile:
            content = infile.read()

        # Modify the content (example: reverse text + uppercase)
        modified = content.upper()[::-1]

        # Write modified version to a new file
        with open("modified_" + filename, "w") as outfile:
            outfile.write("=== MODIFIED VERSION ===\n")
            outfile.write(modified)

        print(f"✅ Success! Modified file saved as modified_{filename}")

    except FileNotFoundError:
        print("❌ Error: File not found. Please check the filename and try again.")
    except PermissionError:
        print("❌ Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"⚠️ Unexpected error: {e}")


if __name__ == "__main__":
    process_file()
