class employee:
    def __init__(self):
       print("Employee created")
    def __del__(self):
        print("Destruction called: ")
def create_obj():
    print("Making object")
    obj=employee()
    print("Function ended")
    return obj
print("Calling Create_obj() function")
create_obj()
print("Program ended")