from database import user_create_db
from database import insert_user
from database import get_user
from database import update_user
from database import delete_user


user_create_db()

while True:
    print("1. Insert User")
    print("2. Get User")
    print("3. Update User")
    print("4. Delete User")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a number")
        continue

    if choice == 1:
        insert_user()
    elif choice == 2:
        get_user()
    elif choice == 3:
        update_user()
    elif choice == 4:
        delete_user()
    elif choice == 5:
        break
    else:
        print("Invalid choice")
