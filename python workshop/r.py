student1:"rakshu"
student2:"poo"
student3:"nayu"
student4:"pree"
student5:"ash"
student6:"ranju"
student7:"raju"
student8:"lathu"
student9:"shilpu"
student10:"manu"
student11:"nagu"

student_names=["rakshu","poo","nayu","pree","ash","ranju","raju","lathu","shilpu","manu","nagu"];
print(student_names)
print("-------------")
print(student_names[1])
print("-------------")
print(student_names[2])
print(student_names[5])
print(student_names[10])
print(student_names[9])

student_names[0]="rakshi"
print(student_names)


student_names[1]="rakshu"
print(student_names)
student_names.append("rak")
print(f"added rak:{student_names}")
student_names.remove("nagu")
print(f"remove nagu:{student_names}")
student_names.remove("rakshi")
print(f"remove rakshi:{student_names}")
student_names.remove("rakshu")
print(f"remove rakshu:{student_names}")

student_names.insert(1,"om")
print(student_names)

student_names.insert(2,"shree")
print(student_names)

student_names.insert(3,"arun")
print(student_names)

student_names.insert(4,"suma")
print(student_names)

student_names.insert(5,"ash")
print(student_names)

student_names.pop(3)
print(student_names)

student_names.pop(4)
print(student_names)

print(f"Length of list:{len(student_names)}")

print(student_names.reverse())
print(student_names)








































































