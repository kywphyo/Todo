from datetime import date
import os.path

today = date.today()
def main():
    print("Today's date:", today)
    if not check_file():
        with open(str(today) + '.txt', 'w') as f:
            f.write("This is a to-do list for " + str(today) + ".\n")
            while True:
                task = input("What do you need to do today? (Type 'done' to finish) ")
                if task.lower() == 'done':
                    break
                f.write('-'+ task + "\n\n")
    else:
        choice = None

        while True:
            show_options()
            choice = int(input("Enter your choice: "))
            if choice == 1 :
                with open(str(today) + '.txt', 'a') as f:
                    while True:
                        task = input("What else do you need to do today? (Type 'done' to finish) ")
                        if task.lower() == 'done':
                            break
                        f.write('-'+ task + "\n\n")
            elif choice == 2: 
                with open(str(today) + '.txt', 'r') as f: 
                    print(f.read())
            elif choice == 3:
                print("Goodbye!") 
                break
            else: 
                print("Invalid choice. Please try again.")
def check_file():
    if os.path.isfile(str(today) + '.txt'):
        return True
    else:
        return False
def show_options():
    print("Options:") 
    print("1. Add a task") 
    print("2. View tasks") 
    print("3. Exit")

if __name__ == "__main__":
    main()  
  