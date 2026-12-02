print ("==============================")
print ("       MI CALCULADORA")
print ("==============================")

while True :
    print ("")
    print ("¿Que operación deseas realizar")
    print ("1.SUMAR")
    print ("2.MULTIPLICACIÓN")
    print ("3.RESTAR")
    print ("4.DIVISIÓN")
    print ("5.SALIR")
    print ("-------------------------------")

    opción = input("Elige una opción : ")

    if opción == "1":
        num1 = input ("Ingresa el primer  numero: ")
        num1 = int(num1)
        num2 = input ("Inpresa el segundo número: ")
        num2 = int(num2)
        print("El resultado de la suma es:",num1 + num2)

    elif opción == "2":
        num1 = input ("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input ("Ingresa el segundo número: ")
        num2 = int(num2)
        print("El resultado de la multiplicación es:",num1 * num2)

    elif opción == "3":
        num1 = input ("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input ("Ingresa el segundo número: ")
        num2 = int(num2)
        print("El resultado de la resta es:",num1 - num2)

    elif opción == "4":
        num1 = input ("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input ("Ingresa el segundo número: ")
        num2 = int(num2)
        print("El resultado de la división es:",num1 / num2)

    elif opción == "5":
        print("¡Gracias por usar la caculadora!")
        break

    else:
        print("opción incorrecta.Intenta nuevamente.")

    #Aqui podedos agregar mas operaciones;como restas.

    print("===========================")
    print ("    Hasta pronto!")
    print ("==========================")