edad = int(input('Ingrese su edad: '))

if edad < 12 :
 print('Niño, pasa gratis')

elif edad <= 17:
 print('Adolecente, media tarifa ')

elif edad <= 64:
 print('Adulto, tarifa completa ')

else:
 print('adulto mayor, media tarifa')