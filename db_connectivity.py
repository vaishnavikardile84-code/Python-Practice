import mysql.connector

class EmployeeDb_info:
    
    mydb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "root",
    database = "employee_db"
    )
    
    def insertData(self):
        
        id = int(input("Enter id:"))
        name = input("Enter your name:")
        salary = input("Enter your salary : ")
        dept = input("Enter your department :")
        
        cur = self.mydb.cursor()
        cur.execute("insert into employee (id ,name, salary , dept) values (%s , %s ,%s, %s)",(id,name,salary ,dept))
        self.mydb.commit()
        print("Inserted...")
    
        
    def updateData(self):
        name = input("Enter your name :")
        salary = int(input("Enter your salary :"))
        dept = input("Enter your department : ")
        id = input("ENter your id")
        
        cur = self.mydb.cursor()
        cur.execute("update employee set name = %s, salary = %s , dept = %s WHERE id = %s ",(name, salary,dept, id))
        self.mydb.commit()
        print("updated...!")
        
    def deleteData(self):
        
        id = int(input("ENter your id"))
               
        cur = self.mydb.cursor() 
        cur.execute("delete from employee where id = %s" ,(id ,)) 
        self.mydb.commit()
        print("Deleted..!")
    
    def getAll(self):
        cur = self.mydb.cursor()
        cur.execute("select * FROM employee")
        record = cur.fetchall()
        self.mydb.commit()
        print("got all")

        for r in record:
            print(r)

        cur.close()
        
    def getone(self):
        id = int(input("Enter id :"))
        
        cur = self.mydb.cursor()
        cur.execute("select * from employee"),(id)
        record = cur.fetchone()
        print(record)
        
        for r in record:
            print(r)
            
    print("get one")         
emp = EmployeeDb_info()
# emp.insertData()  
# emp.updateData()  
# emp.deleteData() 
# emp.getAll() 
# emp.getone()  
        
Num = int(input("Enter a number : "))

match Num :

    case  1 :
     emp.insertData()
    case  2 :
     emp.updateData()
    case 3 :
     emp.deleteData()
    case 4 :
     emp.getAll()
    case  5 :
     emp.getone()
    case 6 :
     print("Invalid num")

