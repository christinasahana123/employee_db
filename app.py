import mysql.connector
from tabulate import tabulate

conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Sahana@123",
    database = "python_db"
)


def insert_emp(name,age,salary):
    cur = conn.cursor()
    sql = "insert into employee(name,age,salary) values (%s,%s,%s)"
    data = (name,age,salary)
    cur.execute(sql,data)
    conn.commit()
    print("value inserted successfully")
    print()

def update_emp(name,age,salary,id):
    cur = conn.cursor()
    sql = "update employee set name = %s,age = %s, salary = %s where emp_id = %s"
    data = (name,age,salary,id)
    cur.execute(sql,data)
    conn.commit()
    print("value updated successfully")
    print()

    

def delete_emp(id):
    cur = conn.cursor()
    sql = "delete from employee where emp_id =%s"
    data =(id,)
    cur.execute(sql,data)
    conn.commit()
    print("data deleted successfully")
    print()


def select_emp():
    cur = conn.cursor()
    sql ="select * from employee"
    cur.execute(sql)
    row = cur.fetchall()
    print(tabulate(row,headers = ["ID","NAME","AGE","SALARY"]))
    
    print()




def menu():
    while (True):
        print("##### MAIN MENU #####")
        print("1.insert an entry ")
        print("2.update and entry ")
        print("3.delete an entry  ")
        print("4.select and entry")
        print("5.exit")
        choice = input("Enter the operation to be done:")

        if choice == "1":
            name = input("enter the name: ")
            age = int(input("enter the age: "))
            salary = int(input("enter the salary: "))
            insert_emp(name,age,salary)
        elif choice =="2":
            id = int(input("enter the id of emplyee need to be updated: "))
            name = input("enter the name: ")
            age = int(input("enter the age: "))
            salary = int(input("enter the salary: "))
            update_emp(name,age,salary,id)
        elif choice == "3":
            id = int(input("enter the id of emplyee need to be deleted: "))
            delete_emp(id)
        elif choice == "4":
            select_emp()
        elif choice == "5":
            print("program exited successfully")
            print("\n")
            exit()
            
        else:
            print("enter a valid operation...")    
            print ("\n")       



menu()





    

