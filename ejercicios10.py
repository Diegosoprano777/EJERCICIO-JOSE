num1 = int(input("Ingrese el primer número: "))
num2 = int(input("Ingrese el segundo número: "))

if num1 == num2:
    print("Los números son iguales")
elif num1 + num2 > 100:
    print("La suma es mayor a 100")
else:
    print("Los números no son iguales y su suma no supera 100")
