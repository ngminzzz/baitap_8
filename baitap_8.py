# 1.to handle a ZeroDivisionError exception when dividing a number by zero.
try:
    numerator = int(input("nhap tu so: "))
    denominator = int(input("nhap mau so: "))

    result = numerator / denominator
    print(result)
except ZeroDivisionError:
    print("loi khong chia cho 0.")

# 2.that prompts the user to input an integer and raises a ValueError exception if the input is not a valid integer.

try:
    numerator = int(input("nhap so nguyen: "))
except ValueError:
    print("loi gia tri nhap ko phai so nguyen.")

# 3.that prompts the user to input two numbers and raises a TypeError exception if the inputs are not numerical.

try:
    a = input("so thu nhat: ")
    b = input("so thu hai: ")

    print("tong la:", a + b)
except ValueError:
    raise TypeError("loi ca hai gia tri phai la so.")


# 4.that executes an operation on a list and handles an IndexError exception if the index is out of range.

try:
    numbers = [10, 20, 30, 40, 50]

    index = int(input("nhap chi so phan tu muon lay: "))

    print("phan tu tai vi tri", index, "la:", numbers[index])

except IndexError:
    print("chi so vuot qua pham vi danh sach")

# 5.that prompts the user to input a number and handles a KeyboardInterrupt exception if the user cancels the input.

try:

    number = int(input("nhap so: "))
    print("nhap:", number)

except KeyboardInterrupt:
    print("\nnguoi dung da huy nhap (Ctrl + C).")


# 6.that executes division and handles an ArithmeticError exception if there is an arithmetic error.translate into vietnamese

try:

    a = int(input("nhap tu: "))
    b = int(input("nhap mau: "))

    result = a / b
    print("ket qua:", result)

except ArithmeticError:
    print("loi so khong thuc hien phap chia.")

