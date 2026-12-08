print("SISTEMA DE NOMINA CLOUD 360")
print("----------------------------")
#Solicitud de datos del consultor
nombre = input("Ingrese el nombre del consultor: ")
cedula = input("Ingrese la cedula: ")
#Validacion de cedula ECUATORIANA
cedula_valida = False
if len(cedula) == 10 and cedula.isdigit():
    provincia = int(cedula[:2])
    tercero = int(cedula[2])
    if provincia >= 1 and provincia <= 24 and tercero < 6:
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
    print("Cedula incorrecta")
cargo = input("Ingrese el cargo: ")
#Datos para calcular sueldos de los consultores
sueldo_base = float(input("Ingrese el sueldo: "))
horas_extra = int(input("Ingrese numero de horas extra: "))
bono = float(input("Ingrese el bono obtenido"))
anticipos = float(input("Ingrese el valor de anticipo: "))
#Muestra los datos que se ingreso
print("DATOS DEL CONSULTOR")
print("Nombre:", nombre)
print("Cedula:", cedula)
print("Cargo", cargo)
print("Sueldo base:", sueldo_base)
print("Horas extra", horas_extra)
print("Bono:", bono)
print("Anticipos:", anticipos)

#ffh