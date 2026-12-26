print("=====================================")
print("      FEES MANAGEMENT SYSTEM")
print("=====================================")

student = {}
payment_count = 0

def register_student(name, reg_number, total_fees):
    global student

    student["name"] = name.title()
    student["reg_number"] = reg_number
    student["total_fees"] = total_fees
    student["balance"] = total_fees
    student["payment"] = 0
    return True

def make_payment(amount):
    global payment_count

    if amount <= 0 or amount > student["balance"]:
        return False

    student["payment"] += amount
    
    student["balance"] -= amount
    payment_count += 1

    return True

def display_fees_details():
    print("\n----------STUDENT FEES DETAILS-----------")

    print("Student name:", student["name"])
    print("Registration number:", student["reg_number"])
    print("School Fees Amount: MWK", f"{student['total_fees']:,.2f}")
    print("Fees Amount Paid: MWK", f"{student['payment']:,.2f}")
    print("Successful Payment No:", payment_count)
    print("Outstanding Fees Balance: MWK", f"{student['balance']:,.2f}")
    if student["balance"] == 0:
        print("\nFEES PAYMENT COMPLETED")

    else:
        print("\nYOU HAVE A FEES BALANCE TO SQUARE")
    
student_name = input("\nEnter Student Name: ").strip().title()
while student_name == "":
    print("Name cannot be Empty")
    student_name = input("Enter Student Name: ").strip().title()

regnumber = input("Enter Student Regstration Number: ")
while regnumber == "":
    print("Registration Number Cannot be Empty")
    regnumber = input("Enter Student Regstration Number: ")

school_fees = float(input("Enter School Fees Amount: "))
while school_fees <= 0:
    print("Amount cannot be less than Zero!")
    school_fees = float(input("Enter School Fees Amount: "))

register_student(student_name, regnumber, school_fees)
print("\nSTUDENT SUCCESSSFULLY REGISTERED")

#----------------------main program------------------------

while True:
    print("\n=============================")
    print("       Student menu")
    print("=============================")

    print("1. Make Payment")
    print("2. Display Student Details")
    print("3. Check Fees Balance")
    print("4. Exit")

    choice = int(input("\nSelect Your Choice: "))

    if choice == 1:
        fees_payment = float(input("Enter Amount to pay: "))
        if make_payment(fees_payment):
            print("\nPAYMENT SUCCESSFULLY DONE")
            print("Total Amount Paid: MWK", f"{student['payment']:,.2f}")
            print("Fees Balance:", f"{student['balance']:,.2f}")
            print("Successful Payment No:", payment_count)

            if student["balance"] == 0:
                print("\nFEES PAYMENT SUCCESSFULLY COMPLETED")            

        else:
            print("\nINVALID INPUT")
            print("Your fees balance is: MWK", f"{student['balance']:,.2f}")    
            
    elif choice == 2:
        student_search  = input("Enter Student Registration Number: ")
        if student_search == student["reg_number"]:
            display_fees_details()

        else:
            print("\nNo student found matched with your reg number")

    elif choice == 3:
        reg_num = input("Enter Student Registration Number: ")
        if reg_num == student["reg_number"]:
            print("\nStudent Name:", student["name"])
            print("Fees Balance:", f"{student['balance']:,.2f}")

        else:
            print("\nNo student found matched with your reg number")

    elif choice == 4:
        print("\nGOODBYE!")
        break
    else:
        print("\nINVALID SELECTION")

        
