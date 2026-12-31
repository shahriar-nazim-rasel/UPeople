def read_feedback_safely(filename="feedback.txt"):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            print(f"Successfully opened '{filename}'.")
            lines = file.readlines()
            print(f"Read {len(lines)} feedback entries.")
    except FileNotFoundError:
        print("File not found. Please create feedback.txt first.")
    except PermissionError:
        print("Permission denied. Close the file and try again.")
    finally:
        print("Operation completed.")

read_feedback_safely()
