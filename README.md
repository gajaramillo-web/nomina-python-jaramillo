SISTEMA DE NOMINA CLOUD 360
Descripción del proyecto

Este proyecto fue desarrollado en Python como parte de la actividad integradora de Programación I de la Universidad ECOTEC.

El programa permite ingresar los datos de un consultor, realizar el cálculo de su sueldo mensual y mostrar los resultados de manera ordenada.

Datos que solicita
Nombre del consultor.
Cédula ecuatoriana.
Cargo.
Sueldo base.
Número de horas extra.
Bono adicional.
Valor de anticipos.
Validaciones del programa

El sistema realiza las siguientes validaciones:

Comprueba que la cédula tenga 10 dígitos y que su dígito verificador sea correcto.
Verifica que las horas extra estén entre 0 y 60.
No permite ingresar valores negativos en sueldo, bono y anticipos.
Controla errores cuando se ingresan letras en campos numéricos.
Cálculos realizados

El programa utiliza las siguientes fórmulas:

Valor por hora = Sueldo base / 240.
Horas extra = Horas trabajadas × Valor por hora × 1.5.
Total de ingresos = Sueldo base + Horas extra + Bono.
Aporte IESS = Total de ingresos × 9.45 %.
Total de descuentos = Aporte IESS + Anticipos.
Sueldo neto = Total de ingresos - Total de descuentos.
Clasificación salarial

Según el sueldo neto obtenido, el programa clasifica al consultor en:

Rango bajo: menos de $500.
Rango medio: entre $500 y $1.000.
Rango alto: más de $1.000.
Ejecución del programa

Para ejecutar el sistema:

Tener Python instalado.
Descargar el archivo nomina.py.
Abrir el archivo desde Visual Studio Code.
Ejecutar el programa.
Ingresar los datos solicitados.

Realizado por:
Galo Jaramillo
Universidad ECOTEC
Programación I

Colaboración de mejora:

Darío Ibáñez: mejoré la validación para que el programa acepte únicamente respuestas S o N al preguntar si se desea realizar otro cálculo.

Richard Campoverde: agregué una validación para que, si se ingresa una cédula incorrecta, el programa permita corregirla sin finalizar.

Kevin Crespo: mejoré la validación de anticipos para que, cuando superen los ingresos, se pueda ingresar nuevamente el valor.

Este proyecto contempla la participación de tres compañeros mediante GitHub, quienes realizarán aportes al código como parte de la actividad integradora.
