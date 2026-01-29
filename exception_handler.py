class InsufficientBalanceError(Exception):
      pass
def balance_validation(amount):
    try:
        if amount < 500:
            raise InsufficientBalanceError("Sorry amount should be more than 500")
    except InsufficientBalanceError as ex:
        print(f"Error occurred: {ex}")


def mul_operation(val1, val2):
    try:
        result = val1 / val2
        print(f"val1: {val1} val2: {val2} with result: {result}")
    except ZeroDivisionError as ex:
        print(f"ZeroDivisionError happened with details: {ex}")
    else:
        print("mult_operation is succeed!")
    finally:
        print("I will always execute irrespective of exception happened or not happened")
        print("I am going to close db connections/files")

def file_data():
    try:
        f = open("sample.txt")
        data = f.read()
    except FileNotFoundError:
        print("File Not Found error")
    finally:
        print("Closing file")
        if 'f' in locals():
            f.close()


mul_operation(10,20)
print("************ Second call started **********")
mul_operation(10,0)
print("************ Third call started **********")
balance_validation(450)

print(">>>>>>>>>>>>> Closing file inside finally block <<<<<<<<<<<<<<<<<<")
file_data()