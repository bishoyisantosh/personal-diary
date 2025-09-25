# personal_diary.py
import os

def display_menu():
    print("\n--- Personal Diary ---")
    print("1. Add a new entry")
    print("2. View all entries")
    print("3. Exit")

def add_entry():
    date = input("Enter date (YYYY-MM-DD): ")
    note = input("Write your diary entry: ")
    
    with open("diary.txt", "a") as file:
        file.write(f"{date}: {note}\n")
    print("Entry saved successfully!")

def view_entries():
    if not os.path.exists("diary.txt"):
        print("No entries found.")
        return
    
    print("\n--- Your Diary Entries ---")
    with open("diary.txt", "r") as file:
        for line in file:
            print(line.strip())

def main():
    while True:
        display_menu()
        choice = input("Choose an option: ")
        
        if choice == "1":
            add_entry()
        elif choice == "2":
            view_entries()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
