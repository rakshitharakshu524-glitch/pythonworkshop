class aadhar:
    def __init__(self,name,aadhar_number,dob,finger_print,retina):
        self.name=name
        self.aadhar_number=aadhar_number
        self.dob=dob
        self.finger_print=finger_print
        self.__retina=retina

    def display_userData(self):
        print(f"retina:{self.__retina},aadhar number:{self.aadhar_number}")

    def getRetina(self):
        return self.__retina


var=aadhar("rakshu",90099,"10-jun-2003","hjhkh","okk")
var.display_userData()
retina_var=var.getRetina()
print(retina_var)