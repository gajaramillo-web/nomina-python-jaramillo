print("SISTEMA DE NOMINA CLOUD 360")
print("----------------------------")
#Solicitud de datos del consultor
nombre = input("Ingrese el nombre del consultor: ")
#Validacion de cedula
cedula_valida =  False
while cedula_valida == False:
    cedula = input("Ingrese la cedula: ")
    if len(cedula) == 10 and cedula.isdigit():
        provincia = int(cedula[:2])
        tercero = int(cedula[2])
        if ((provincia >= 1 and provincia <= 24) or provincia == 30) and tercero < 6:  #Acepta código de provincia 30 
            coeficiente = [2,1,2,1,2,1,2,1,2]
            suma = 0
            for i in range(9):
                numero = int(cedula[i]) * coeficiente[i]
                if numero >= 10:
                    numero = numero - 9
                suma = suma + numero
            verificador = (10 - suma % 10) % 10
            if verificador == int(cedula[9]):
                cedula_valida = True
    if cedula_valida:
        print("Cedula valida")
    else:
        print("Cedula incorrecta, ingrese nuevamente")
cargo = input("Ingrese el cargo: ")
#Datos para calcular sueldos de los consultores
while True:
    try:
        sueldo_base = float(input("Ingrese el sueldo: "))
        if sueldo_base > 0:                                   # sueldo debe ser mayor a 0
            break
        else:
            print("Error: el sueldo debe ser mayor a 0")
    except ValueError:
        print("Error: ingrese un valor numerico valido")
#Validacion de horas extra
while True:
    try:
        horas_extra = int(input("Ingrese el numero de horas extra: "))
        if horas_extra >= 0 and horas_extra <= 60:
            break
        else:
            print("Error: las horas extra deben estar entre 0 y 60")
    except ValueError:
        print("Error: ingrese un numero entero valido")
while True:
    try:
        bono = float(input("Ingrese el bono obtenido: "))
        if bono >= 0:
            break
        else:
            print("Error: el bono no puede ser negativo")
    except ValueError:
        print("Error: ingrese un valor numerico valido")
while True:
    try:
        anticipos = float(input("Ingrese el valor de anticipo: "))
        if anticipos >= 0:
            break
        else:
            print("Error: el anticipo no puede ser negativo")
    except ValueError:
        print("Error: ingrese un valor numerico valido")
#Calculo de valores para sueldo
valor_hora = sueldo_base / 240
total_horas_extra = horas_extra * valor_hora * 1.5
total_ingresos = sueldo_base + total_horas_extra + bono
aporte_iess = total_ingresos * 0.0945
total_descuentos = aporte_iess + anticipos
sueldo_neto = total_ingresos - total_descuentos
if sueldo_neto < 500:
    clasificacion = "Rango Bajo"
elif sueldo_neto <= 1000:
    clasificacion = "Rango Medio"
else:
    clasificacion = "Rango Alto"
#Muestra los datos que se ingreso
print("DATOS DEL CONSULTOR")
print("Nombre:", nombre)
print("Cedula:", cedula)
print("Cargo", cargo)
print("Sueldo base: {:.2f}".format(sueldo_base))
print("Horas extra", horas_extra)
print("Bono: {:.2f}".format(bono))
print("Anticipos: {:.2f}".format(anticipos))
print("Valor por hora: {:.2f}".format(valor_hora))
print("Total horas extra: {:.2f}".format(total_horas_extra))
print("Total de ingresos: {:.2f}".format(total_ingresos))
print("Aporte al IESS: {:.2f}".format(aporte_iess))
print("Total descuentos: {:.2f}".format(total_descuentos))
print("Su sueldo neto es: {:.2f}".format(sueldo_neto))
print("Clasificacion salarial a la que pertenece:", clasificacion)
input("Presione Enter para finalizar el programa...")
#-----------------GRACIAS---------------