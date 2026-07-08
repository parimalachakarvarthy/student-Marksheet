# ------------STUDENT MARKSHEET SYSTEM------------
# ---------(Database connectivity)
import pyodbc
conn=pyodbc.connect(
    'Driver={SQL Server};''Server=DESKTOP-C4FH399;''Database=studentmarksheet;''Trusted_Connection=yes;')
# ..print("Connected Successfully")
cursor=conn.cursor()
# ---------Getting the Input(Insertion)-------
stud_id=int(input("Enter the Student_ID:"))
s_name=input("Enter the student Name:")
Tamil=int(input("Enter the Tamil Mark:"))
English=int(input("Enter the English Mark:"))
Maths=int(input("Enter the Maths Mark:"))
Total=Tamil+English+Maths
Average=Total/3
if Tamil>=35 and English>=35 and Maths>=35:
    Result="Pass"
else:
    Result="Fail"

# ------Query command-------------
query=""" insert into studentmark values(?,?,?,?,?,?,?,?)"""

# ------Exection of the Project---------
cursor.execute(query,stud_id,s_name,Tamil,English,Maths,Total,Average,Result)
conn.commit()
print("Student Marks Saved Successfully")
# ---------------------------------------
# view/search (All datas)
print("Student Records")
cursor.execute("Select*from studentmark")
rows=cursor.fetchall()
for row in rows:
    print(row)
# ---------------------------------------
# search the single data
search_id=int(input("Enter the student searching ID  :"))
cursor.execute("select*from studentmark where stud_id=?",search_id)
student=cursor.fetchone()
if student:
    print(student)
else:
    print("student is not found")

# ------------------------------------------
# ----UPDATE THE DATAS---------------------
upd_id=int(input("Enter the Student updated Id  :"))
new_sname=input("Enter the new student name  :")
new_tamil=int(input("Enter the new Tamil Mark  : "))
new_english=int(input("Enter the new English Mark   :"))
new_maths=int(input("Enter the new Maths Mark   :"))
new_total=new_tamil+new_english+new_maths
new_average=new_total/3
if new_tamil>=35 and new_english>=35 and new_maths>=35:
    new_result="Pass"
else:
    new_result="Fail"

query=""" update studentmark set s_name=?,Tamil=?,English=?,Maths=?,Total=?,Average=?,Result=?
where stud_id=?"""
cursor.execute(query,new_sname,new_tamil,new_english,new_maths,new_total,new_average,new_result,upd_id)
conn.commit()
print("Student Mark Updated Successfully")

# ------------------------------------------------
# ------DELETE THE DATAS------------
del_id=int(input("Enter the deleted Id :"))
query=""" delete  from studentmark where stud_id=?"""
cursor.execute(query,del_id)
conn.commit()
print("Delete the data successfully")
conn.close()

---------------------Database coding------------
----------Student Marksheet System Using Python and SQL-----
---------StudentMarksheet DB Creation-----
create database studentmarksheet
-----StudentMark Table Creation---------
create table studentmark(stud_id int primary key,s_name varchar(100),
Tamil int,English int,Maths int,Total int,Average float,Result varchar(10))
select * from studentmark
select count(*) as Totalstudent from studentmark 

