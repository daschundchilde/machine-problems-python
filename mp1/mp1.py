import os


records = []

def add(name, q1, q2, q3):
    records.append({'name': name, 'q1': q1, 'q2': q2, 'q3': q3})
    print(f"Record of {name} added successfully.")
    return

def delRec(name):
    for rec in records:
        if rec['name'] == name:
            records.remove(rec)
            print(f"Record of {name} deleted successfully.")
            return
    print(f"Record of {name} not found.")

def save_records():
    with open('records.txt', 'w') as f:
        for rec in records:
            f.write(f"{rec['name']},{rec['q1']},{rec['q2']},{rec['q3']}\n")
    print("Records saved to file.")

def load_records():
    loaded = []
    if os.path.exists('records.txt'):
        with open('records.txt', 'r') as f:
            for line in f:
                name, q1, q2, q3 = line.strip().split(',')
                loaded.append({
                    'name': name,
                    'q1': int(q1),
                    'q2': int(q2),
                    'q3': int(q3)
                })
        print("Records loaded from file.")
    else:
        print("No records file found.")
    return loaded

def display():
    if not records:
        print("No records to display.")
        return

    print("Records:")
    for rec in records:
        print(f"Name: {rec['name']}, Quiz 1: {rec['q1']}, Quiz 2: {rec['q2']}, Quiz 3: {rec['q3']}")

def start():
    records.extend(load_records())

    def menu():
        print("\nMenu:")
        print("1. Add Record")
        print("2. Update Record")
        print("3. Delete Record")
        print("4. Display Records")
        print("5. Exit")
        return int(input("Enter your choice: "))

    while True:
        choice = menu()

        if choice == 1:
            name = input("Enter name: ")
            q1 = int(input("Enter Quiz 1: "))
            q2 = int(input("Enter Quiz 2: "))
            q3 = int(input("Enter Quiz 3: "))
            add(name, q1, q2, q3)

        elif choice == 2:
            name = input("Enter name to update: ")
            q1 = int(input("Enter new Quiz 1: "))
            q2 = int(input("Enter new Quiz 2: "))
            q3 = int(input("Enter new Quiz 3: "))
            delRec(name)
            add(name, q1, q2, q3)

        elif choice == 3:
            name = input("Enter name to delete: ")
            delRec(name)

        elif choice == 4:
            display()

        elif choice == 5:
            save_records()
            print("Exiting program.")
            break

        else:
            print("Invalid choice. Please try again.")

start()