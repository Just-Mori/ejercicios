precio = float(input("ingrese precio: "))
socio = input("es usted socio? (s/n): ")

if precio > 50000 and socio == ('s'):
    descuento = 0.20
elif precio > 50000 and socio == ('n'):
    descuento = 0.10

elif precio <= 50000 and socio == ('s'):
    descuento = 0.5

else:
    descuento = 0


final = precio * (1 - descuento)
print(f"Final: ${final:.2f}")