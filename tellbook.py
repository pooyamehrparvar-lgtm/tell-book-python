import os
import pickle
contacts={}

class contact:
    def __init__(self,number,fn,ln,address):
        self.number=number
        self.firstname=fn
        self.lastname=ln
        self.address=address

def displayMenu():
       print("===Contact Manager===")
       print("totalcontacts:{0}".format(len(contacts)))
       print("1.add contact")
       print("2.remove contact")
       print("3.update contact")
       print("4.find contact")
       print("5.list")
       print("6.exit")
def saveContact():
        with open ("contacts.dat","bw") as filehandler:
            pickle.dump(contacts,filehandler)
       
       
       
       
       
       
       
       
def addContact():
    os.system("cls")
    number=input("enter number:" )
    if number in contacts:
        input("number exists,enter enter to go back")
        return
              
        
        
  
    else:
        
        firstname=input("enter firstname: ")
        lastname=input("enter lastname: ")
        address=input("enter address: ")
        contacts[number]=contact(number,firstname,lastname,address)
        saveContact()

def removeContact():
    number=input("enter number: ")
    if number in contacts:
        del contacts[number]
        saveContact()
        input("contact deleted,enter to go back")
    else:
        input("number does not exist !!,nter to go back")

def updateContact():
        number=input("enter number: ")
        if number in contacts:
            firstname=input("firstname({0}):".format(contacts[number].firstname))
            lastname=input("firstname({0}):".format(contacts[number].lastname))
            address=input("firstname({0}):".format(contacts[number].address))
            contacts[number].firstname=firstname
            contacts[number].lastname=lastname
            contacts[number].address=address
            saveContact()
        else:
            input("number does not exist,enter to go back")
            
def findContact():
        number=input("enter number: ")
        if number in contacts:
            print("{0} {1} {2}:{3}".format(contacts[number].firstname,contacts[number].lastname,contacts[number].address,contacts[number].number))
            input("found")
        else:
            input("number does not exist")
            
def listContact():
        for key in contacts:
            print("{0} {1} {2} {3}".format(contacts[key].firstname,contacts[key].lastname,contacts[key].address,contacts[key].number))
        input("press to continue")
       
       
       
      
if os.path.exists("contacts.dat"):
    with open ("contacts.dat","br")as filehandler:
        contacts=pickle.load(filehandler)
       
       
       
while True:
    os.system('cls')
    displayMenu()
    option=input("enter an option: ")
    if option=="1":
        addContact()
    elif option=="2":
        removeContact()
    elif option=="3":
        updateContact()
    elif option=="4":
        findContact()
    elif option=="5":
        listContact()
    elif option=="6":
        break
 