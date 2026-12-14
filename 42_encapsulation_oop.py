# Encapsulation:
    # hint: Python has no true private members. 
    # intead it relies on name mangling.

    # Def: Encapsulation means bundling data and the code
    # that works on that data together in one unit (class).
    # and controling how outside code access or change the data.


# -- Example:

class BankAccount:
    Bank = 'State Bank Of India'    # Class Vaiables
    Branch = 'Ameerpet'

    def __init__(self, ac_holder, dob, gender, email):
        self.ac_holder = ac_holder    # Public Instance Variables
        self._dob       = dob         # Protected Instance Variable (No Enforcement, Just hint)
        self.__gender   = gender      # Private Instance Variable
        self.__email     = email

    def open_account(self):
        print("Congrats..! for opening a new account.")

    def close_account(self):
        print("Sorry to see you leaving..")


    # def email(self):
    #     return self.__email

    @property
    def email(self):
        return self.__email

    @property
    def gender(self):
        return self.__gender

    @email.setter
    def email(self, value):
        self.__email = value

    @gender.setter
    def gender(self, value):
        self.__gender = value


    
# ba1 = BankAccount("Adam Hawk", '12/4/2002', 'Male', 'adam.hawk@gmail.com')

# ba1.ac_holder = 'Stuert Binni'
# ba1._dob = '23/7/2005'

# print(ba1.ac_holder)
# print(ba1._dob)
# print(ba1.__gender)   # 'BankAccount' object has no attribute '__gender'
# print(ba1._BankAccount__gender)  # Name Mangling
# print(ba1.__dict__)


#---------------------

ba2 = BankAccount('Sara Klark', '23/4/1998', 'Female', 'sara.k123@gmail.com')

# print(ba2.__email)  # external access
# print(ba2.email())  # Internal access

ba2.email = 'sara@gmaill.com'
ba2.gender = 'Male'
print(ba2.email)      # Internal access more pythonic (getter with decorator)
print(ba2.gender)

