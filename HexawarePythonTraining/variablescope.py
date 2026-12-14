
print(" 25. Local and Global Variables")

company = "ABC Technologies"
def employee():
    name = "Ravi"
    print("Employee:", name)
    print("Company:", company)

def update_company():
    global company
    company = "XYZ Technologies"


employee()

update_company()

print("Updated company:", company)

print("\n")
