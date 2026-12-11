import mysql.connector

class EmployeeDb_info:
    
    mydb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "root",
    database = "employee_db"
    )
    
    def insertData(self):
        cur = self.mydb.cursor()
        cur.execute("insert into employee (id ,name, salary , dept) values (%s , %s ,%s, %s)", (13,'kartik', '4 LPA','Data analytics'))
        self.mydb.commit()
        print("Inserted...")
    
        
    def updateData(self):
        cur = self.mydb.cursor()
        cur.execute("update employee set name = %s, salary = %s , dept = %s WHERE id = %s ",('ganesh', '3 LPA','cybersecurity', 13))
        self.mydb.commit()
        print("updated...!")
        
    def getAll(self):
        cur = self.mydb.cursor()
        cur.execute("select * from employee")
        record = cur.fetchall()
        self.mydb.commit()
        print("get all") 
        
    def deleteData(self):
        cur = self.mydb.cursor() 
        cur.execute("delete from employee where id = %s" ,(13,)) 
        self.mydb.commit()
        print("Deleted..!")
    
    def getAll(self):
        cur = self.mydb.cursor()
        cur.execute("SELECT * FROM employee")
        record = cur.fetchall()

        for r in record:
            print(r)

        cur.close()
        
    def getone(self):
        cur = self.mydb.cursor()
        cur.execute("select * from employee")
        record = cur.fetchone()
        print(record)
        
        for r in record:
            print(r)
            
        
    print("get one")


            
            
          
emp = EmployeeDb_info()
emp.insertData()  
emp.updateData()  
emp.deleteData() 
emp.getAll() 
emp.getone()  
        

