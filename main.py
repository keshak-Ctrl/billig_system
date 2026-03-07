import admin
import customer

print("SMART STORE SYSTEM")

print("1 Admin")
print("2 Customer")

choice=input("Select mode: ")

if choice=="1":
    admin.add_product()

elif choice=="2":
    import customer