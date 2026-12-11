import mysql.connector

mydb = mysql.connector.Connect(
    host="localhost",
    user="root",
    password = "root",
    database ="students"
)

point = mydb.cursor()
query = "INSERT INTO student_info VALUES (%s,%s,%s,%s)"
data = (121,"vaish",24,"python")

point.execute(query , data)
mydb.commit()
print("inserted sucessfully ! congratulationssssssss")
point.close()



# if mydb.is_connected():
#     print("db connected")
# else:
#     print("not connected")

