import mysql.connector as sqltor

conn = sqltor.connect(
    host="localhost",
    user="root",
    passwd="123",
    database="student_db"
)
cursor = conn.cursor()



def add_student():
    print("\nAdding student...")
    
    name1 = input("Enter Name: ")

    id1 = int(input("Enter id: "))
    course1 = input("Enter course: ")
    phonenumber1 = int(input("Enter phone number: "))
    
    
    sql = "INSERT INTO student (name, id, course, phone_number) VALUES (%s, %s, %s, %s)"
    values = (name1, id1, course1, phonenumber1)
    
    cursor.execute(sql, values)
    conn.commit()
    print("Student added successfully!")

def veiw_student():
    print("\nViewing all students:")
    
    cursor.execute("SELECT * FROM student")
    for row in cursor.fetchall():
        print(row)

def search_student():
    search = int(input("Enter id: "))
    
    cursor.execute("SELECT * FROM student WHERE id=%s", (search,))
    result = cursor.fetchall()
    
    if result:
        print(result)
    else:
        print("Student not found")

def update_student():
    print("\nUpdate student:")
    student_id = int(input("Enter existing student id to update: "))
    update_name = input("Enter new name: ")


    cursor.execute("SELECT * FROM student WHERE id=%s", (student_id,))
    student = cursor.fetchone()
    
    if not student:
        print("Student ID not found!")
        return  # This exits the function early if the student doesn't exist

    # If student exists, show them an update menu
    print("\nWhat would you like to update?")
    print("1 = Update Name")
    print("2 = Update Course")
    print("3 = Update Phone Number")
    choice = int(input("Enter choice (1-3): "))
    
    if choice == 1:
        new_name = input("Enter new name: ")
        sql = "UPDATE student SET name=%s WHERE id=%s"
        cursor.execute(sql, (new_name, student_id))
        conn.commit()
        print("Name updated successfully!")
        
    elif choice == 2:
        new_course = input("Enter new course: ")
        sql = "UPDATE student SET course=%s WHERE id=%s"
        cursor.execute(sql, (new_course, student_id))
        conn.commit()
        print("Course updated successfully!")
        
    elif choice == 3:
        new_phone = int(input("Enter new phone number: "))
        sql = "UPDATE student SET phone_number=%s WHERE id=%s"
        cursor.execute(sql, (new_phone, student_id))
        conn.commit()
        print("Phone number updated successfully!")
        
    else:
        print("Invalid choice! No changes made.")

def delete_student():
    delete1 = int(input("Enter id whose you want to delete: "))
    cursor.execute("DELETE FROM student WHERE id=%s", (delete1,))
    conn.commit()
    print("Student deleted successfully!")


while True:
    print("\n--- Student Management System ---")
    print("1=Add student")
    print("2=View all students")
    print("3=Search student")
    print("4=Update student")
    print("5=Delete student")
    print("6=Exit")
    
    number = int(input("Enter number 1 to 6: "))
    
    if number == 1:
        add_student()
    elif number == 2:
        veiw_student()
    elif number == 3:
        search_student()
    elif number == 4:
        update_student()
    elif number == 5:
        delete_student()
    elif number == 6:
        print("Exiting application. Goodbye!")
        break
    else:
        print("Invalid choice, please try again.")