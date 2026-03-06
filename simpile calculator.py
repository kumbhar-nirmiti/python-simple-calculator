
num1 = int(input('enter 1st number:'))
num2 = int(input('enter 2nd number:'))

print("choose calclations: \n," \
            "add \n",
            "subtract \n",
            "multiply \n",
            "divide")
cal = input()

if cal =='add':
    ans = num1 + num2
elif cal =='subtract':
    ans = num1 - num2
elif cal =='multiply':
    ans = num1 * num2
elif cal == 'divide':
    ans =num1 / num2

print(ans)