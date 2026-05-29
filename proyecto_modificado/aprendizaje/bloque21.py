# =========================================================
# ENUNCIADO — SISTEMA DE HOSPITAL 🏥
# =========================================================
#
# Un hospital necesita manejar:
#
# - Pacientes
# - Médicos
# - Consultas médicas
#
# El sistema debe aplicar correctamente
# las relaciones UML en código.
#
#
# =========================================================
# CLASES DEL SISTEMA
# =========================================================
#
# Persona
#
# Atributos:
#
# - id
# - nombre
#
#
# ---------------------------------------------------------
#
# Paciente
#
# Debe heredar de Persona.
#
# Atributo adicional:
#
# - seguro
# ---------------------------------------------------------
# Medico
# Debe heredar de Persona.
# Atributo adicional:
# - especialidad
# ---------------------------------------------------------
# Consulta
# Debe:
# - recibir un paciente
# - recibir un médico
# y guardar ambos objetos.
# ---------------------------------------------------------
# Receta
# Debe ser creada dentro de Consulta.
# Atributos:
# - medicina
# - cantidad
# =========================================================
# LO QUE DEBES HACER
# =========================================================
# 1. Identificar:
#
#    - herencia
#    - agregación
#    - composición
# 2. Crear:
#
#    - un paciente
#    - un médico
#    - una consulta
# 3. Crear una receta dentro de la consulta.
# 4. Mostrar información básica del sistema.
#
# =========================================================
# PISTAS
# =========================================================
#
# - Usa herencia donde una clase ES otra.
#
# - Usa agregación cuando una clase RECIBE
#   objetos externos.
#
# - Usa composición cuando una clase CREA
#   objetos internamente.
# =========================================================
# ESPACIO PARA TU SOLUCIÓN
# =========================================================

class persona:
    def __init__(self,id,nombre):
        self.id=id
        self.nombre=nombre
class paciente(persona):
    def __init__(self, id, nombre,seguro):
        super().__init__(id,nombre)
        self.seguro=seguro

class medico(persona):
    def __init__(self,id,nombre,especialidad):
        super().__init__(id,nombre)
        self.especialidad=especialidad

class consulta:
    def __init__(self,paciente,medico):
        #AGREGACION
        self.paciente=paciente
        self.medico=medico
        self.guardar=[] 
    def agregar_receta(self,medicina,cantidad):
        #COMPOSICION
        receta=Receta(medicina,cantidad)
        self.guardar.append(receta)
    def mostrar(self):
    
        print("\n===== CONSULTA =====")

        print(f"Paciente: {self.paciente.nombre}")

        print(f"Médico: {self.medico.nombre}")

        print(f"Especialidad: {self.medico.especialidad}")

        print("\nRECETAS:")

        for receta in self.guardar:

            print(f"{receta.medicina} - {receta.cantidad}")
       
class Receta:
    
     def __init__(self, medicina, cantidad):
         self.medicina = medicina
         self.cantidad = cantidad

    


# =================================================
# CREAR PACIENTE
# =================================================
paciente = paciente(
    "001",
    "Carlos",
    "IESS"
)


# =================================================
# CREAR MEDICO
# =================================================
medico = medico(
    "002",
    "Dra. Maria",
    "Cardiologia"
)


# =================================================
# CREAR CONSULTA
# =================================================
consulta = consulta(
    paciente,
    medico
)


# =================================================
# AGREGAR RECETAS
# =================================================
consulta.agregar_receta(
    "Paracetamol",
    2
)

consulta.agregar_receta(
    "Ibuprofeno",
    1
)


# =================================================
# MOSTRAR INFORMACIÓN
# =================================================
consulta.mostrar()


    # =========================================================
# ENUNCIADO — SISTEMA DE FACTURACIÓN 🧾
# =========================================================
#
# Una empresa necesita un sistema sencillo
# para manejar empleados y facturas.
#
# El sistema debe aplicar relaciones UML
# correctamente.
#
#
# =========================================================
# CLASES DEL SISTEMA
# =========================================================
#
# Persona
#
# Atributo:
#
# - nombre
#
#
# ---------------------------------------------------------
#
# Empleado
#
# Debe heredar de Persona.
#
# Atributo adicional:
#
# - salario
#
#
# ---------------------------------------------------------
#
# DetalleFactura
#
# Atributos:
#
# - producto
# - precio
#
#
# ---------------------------------------------------------
#
# Factura
#
# Debe almacenar varios detalles
# de factura en una lista.
#
#
# =========================================================
# RELACIONES UML
# =========================================================
#
# Herencia:
#
# Empleado ES una Persona.
#
#
# ---------------------------------------------------------
#
# Composición:
#
# Factura contiene DetalleFactura.
#
# Los detalles pertenecen completamente
# a la factura.
#
#
# =========================================================
# LO QUE DEBES HACER
# =========================================================
#
# 1. Crear la clase Persona.
#
# 2. Crear la clase Empleado heredando
#    de Persona.
#
# 3. Crear la clase DetalleFactura.
#
# 4. Crear la clase Factura con una lista
#    llamada detalles.
#
# 5. Crear un método agregar_detalle()
#    para guardar objetos DetalleFactura.
#
# 6. Crear:
#
#    - un empleado
#    - una factura
#    - dos detalles de factura
#
# 7. Agregar los detalles a la factura.
#
# 8. Mostrar:
#
#    - nombre del empleado
#    - salario
#    - productos de la factura
#    - precios
#
#
# =========================================================
# PISTAS
# =========================================================
#
# HERENCIA:
#
# class Empleado(Persona)
#
#
# COMPOSICIÓN:
#
# self.detalles.append(...)
#
#
# =========================================================
# ESPACIO PARA TU SOLUCIÓN
# =========================================================
    

class persona:
    
    def __init__(self, nombre):

        self.nombre = nombre


# =================================================
# HERENCIA
# empleado ES una persona
# =================================================

class empleado(persona):

    def __init__(self, nombre, salario):

        # reutilizar constructor de persona
        super().__init__(nombre)

        self.salario = salario


class detallefactura:

    def __init__(self, producto, precio):

        self.producto = producto
        self.precio = precio


class factura:

    def __init__(self):

        # =================================================
        # COMPOSICION
        #
        # la factura CONTIENE muchos detalles
        #
        # aquí se crea una lista vacía
        # para guardar objetos detallefactura
        # =================================================

        self.detalles = []


    def agregar_detalle(self, detalle):

        # =================================================
        # detalle recibe un objeto detallefactura
        #
        # ejemplo:
        #
        # detalle1 = detallefactura("Laptop",900)
        #
        # factura1.agregar_detalle(detalle1)
        #
        # entonces:
        #
        # detalle = detalle1
        # =================================================


        # =================================================
        # append() mete el objeto dentro de la lista
        #
        # antes:
        #
        # self.detalles = []
        #
        # después:
        #
        # self.detalles = [detalle1]
        # =================================================

        self.detalles.append(detalle)


    def mostrar(self):

        print("\n===== FACTURA =====")

        # =================================================
        # recorrer todos los detalles guardados
        # dentro de la factura
        # =================================================

        for detalle in self.detalles:

            print(
                f"{detalle.producto} - ${detalle.precio}"
            )


# =================================================
# CREAR EMPLEADO
# =================================================

empleado1 = empleado(
    "Carlos",
    1200
)


# =================================================
# CREAR FACTURA
# =================================================

factura1 = factura()


# =================================================
# CREAR DETALLES
# =================================================

detalle1 = detallefactura(
    "Laptop",
    900
)

detalle2 = detallefactura(
    "Mouse",
    25
)


# =================================================
# AGREGAR DETALLES A LA FACTURA
# =================================================

factura1.agregar_detalle(detalle1)

factura1.agregar_detalle(detalle2)


# =================================================
# MOSTRAR RESULTADOS
# =================================================

print("\n===== EMPLEADO =====")

print(f"Nombre: {empleado1.nombre}")

print(f"Salario: ${empleado1.salario}")

factura1.mostrar()
















