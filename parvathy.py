import tkinter as tk
from tkinter import Radiobutton, OptionMenu

window=tk.Tk()
window.title('Student registration form')
window.geometry('400x500')
Student_Name=tk.Label(window,text="Student Name").grid(column=0,row=0)
name=tk.Entry(window).grid(column=1,row=0)

Student_Age=tk.Label(window,text="Age")
age=tk.Entry(window)
Student_Age.grid(column=0,row=3)
age.grid(column=1,row=3)

Student_DOB=tk.Label(window,text="Date of Birth").grid(column=0,row=4)
DOB=tk.Entry(window).grid(column=1,row=4)

Student_Address=tk.Label(window,text="Address")
Address=tk.Text(window)
Student_Address.grid(column=0,row=6)
Address.grid(column=1,row=6)

Gender=tk.Label(window,text="Gender").grid(column=0,row=9)
gender=tk.IntVar()
r=Radiobutton(window,text="Male",variable=gender,value="Male").grid(column=0,row=10)
r2=Radiobutton(window,text="Female",variable=gender,value="Female").grid(column=0,row=11)

Course=tk.Label(window,text="Are you interested in any courses?").grid(column=0,row=12)
course=tk.IntVar()
c=tk.Checkbutton(window,text="Yes",variable=course).grid(column=0,row=13)

Student_courses=tk.Label(window,text="Student Courses").grid(column=0,row=14)
student_course=tk.OptionMenu(window,course,["CS","MATHS","CHEMISTRY","PHYSICS"],"CS","MATHS","CHEMISTRY","PHYSICS").grid(column=0,row=15)

btn=tk.Button(window,text="Submit",command=window.destroy)
btn.grid(column=0,row=17)
window.mainloop()