from Ejer1 import *
from datetime import datetime as dt

# Crear Empresa

miEmpresa = Empresa("INNOVAR GLOBAL")

print(f"Empresa creada: {miEmpresa.get_nombre()}")
print("*" * 40)

# Crear Contratos

fechaInicio1 = dt.now()
fechaInicio2 = dt.now()

contrato1 = Contrato("Indefinido", fechaInicio1)
contrato2 = Contrato("Temporal", fechaInicio2)

print("Contratos creados:")
print(contrato1.mostrar_contrato())
print(contrato2.mostrar_contrato())
print("*" * 20)

# Crear Empleados

admin1 = Administrativo("Santiago Gomez", 860000, contrato1)
operativo1 = Operativo("Hermes Ortega", 120000, contrato2)

print("Empleados creados:")
print(admin1.get_nombre())
print(operativo1.get_nombre())
print("*" * 20)

# Crear Departamento

departamentoTI = Departamento("Tecnología")

departamentoTI.agregar_empleado(admin1)
departamentoTI.agregar_empleado(operativo1)

miEmpresa.agregar_departamento(departamentoTI)

print("Empleados del Departamento Tecnología:")
departamentoTI.mostrar_empleados()
print("*" * 20)

# Mostrar Contratos asociados

print("Información de contratos:")
print(f"{admin1.get_nombre()} - {admin1.get_contrato().mostrar_contrato()}")
print(f"{operativo1.get_nombre()} - {operativo1.get_contrato().mostrar_contrato()}")
print("*" * 20)

# Polimorfismo

print("Cálculo de pagos")
print(f"Pago Administrativo: {admin1.calcular_pago()}")
print(f"Pago Operativo: {operativo1.calcular_pago()}")
print("*" * 20)

# Encapsulamiento

admin1.set_salario(120000)

print("Nuevo salario Administrativo:")
print(admin1.calcular_pago())
print("*" * 20)