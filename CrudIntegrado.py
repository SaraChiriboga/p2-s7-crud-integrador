# 1. Importar Biblioteca de conexión
import pyodbc
from decimal import Decimal

# 2. Declarar variables de Conexión
name_server = 'SARILOLA'
database ='UDEMYTEST1'
username ='pythonconsultor'
password = 'UDLA'
controlador_odbc='SQL Server'

# 3. Crear Cadena de Conexion.
#3.1 Conexion Login SQL
connection_string = f'DRIVER={controlador_odbc};SERVER={name_server};DATABASE={database};UID={username};PWD={password}'

def mostrar_opciones_crud():
    print("\t****************************")  
    print("\t** SISTEMA CRUD UDEMYTEST - CURSOS**")  
    print("\t****************************")  
    print("\tOpciones CRUD:\n")
    print("\t1. Crear registro")
    print("\t2. Consultar registros")
    print("\t3. Actualizar registro")
    print("\t4. Eliminar registro")
    print("\t5. Salir\n\n")
    
def consultar_registros(conexion):
    #Inicio
    try:
        print("\n\t\tCONSULTA CURSOS:\n")  
        # 1.Cree una variable para la cadena de consulta SQL.
        SQL_QUERY = """
        SELECT IDCurso,NombreCurso,Descripcion,PrecioxHora,TipoCurso
        FROM Cursos
        """
        cursor = conexion.cursor()
        cursor.execute(SQL_QUERY)
        records = cursor.fetchall()
        for r in records:
            print(f"{r.IDCurso}\t{r.NombreCurso} \t {r.Descripcion}\t{r.PrecioxHora}\t{r.TipoCurso}")
    
    except Exception as e:
        print("\n \t Ocurrió un error al consultar a SQL Server: \n\n", e)
    
    finally:
        print("\n\n Proceso Consulta Finalizada")
        
def insertar_registros(conexion):
    try:
        print("\n\t\tINSERTAR NUEVO CURSO:\n")  
        # 1.Cree una variable para la cadena de consulta SQL.
        SQL_QUERY = """
        INSERT INTO Cursos
        (IDCurso,NombreCurso,Descripcion,PrecioxHora,TipoCurso)
        VALUES(?,?,?,?,?)
        """
        cursor = conexion.cursor()
        
        ## Ingreso de Informacion
        l_IDCurso = int(input("Ingrese ID del Curso: \t"))
        l_NombreCurso = input("Ingrese Nombre Curso: \t")
        l_Descripcion = input("Ingrese Descripción Curso:\t")
        l_PrecioxHora = float(input("Ingrese Precio por Hora Curso:\t"))
        l_TipoCurso = input("Ingrese Tipo Curso:\t")
         
        cursor.execute( SQL_QUERY,(l_IDCurso,l_NombreCurso,l_Descripcion,l_PrecioxHora,l_TipoCurso))
       
        #Realizar Commit
        cursor.commit()
        
    except Exception as e:
        print("\n \t Ocurrió un error al insertar con SQL Server: \n\n", e)
    
    finally:
        print("\n\n Proceso Inserción Finalizada")

# Función eliminar registros
def eliminar_registro(conexion):
    try:
        print("\n\t\tELIMINAR CURSO:\n")

        id_curso = int(input("\t Ingrese el IDCurso a eliminar: "))

        SQL_DELETE = "DELETE FROM Cursos WHERE IDCurso = ?"
        cursor = conexion.cursor()
        cursor.execute(SQL_DELETE, (id_curso,))
        conexion.commit()

        print(f"\n\t Curso con ID {id_curso} eliminado correctamente.")

    except Exception as e:
        print("\n\t Ocurrió un error al eliminar: \n\n", e)

    finally:
        print("\n\n Proceso Eliminar Finalizado")
        
def actualizar_curso_dinamico(conexion):
    micursor = conexion.cursor()
    
    try:
        id_curso = int(input("\nIngrese ID del curso a modificar: "))
        
        # Verificar ID
        micursor.execute("SELECT IDCurso FROM Cursos WHERE IDCurso = ?", (id_curso,))
        if not micursor.fetchone():
            print(f" El curso con ID {id_curso} no existe.")
            return

        while True:
            print(f"\n--- Menú de Actualización (ID: {id_curso}) ---")
            print("1. Nombre del Curso")
            print("2. Descripción")
            print("3. Precio por Hora (Tipo Money)")
            print("4. Tipo de Curso")
            print("5. Guardar y Salir")

            
            opcion = input("\nSeleccione qué desea actualizar: ")

            match opcion:
                case "1":
                    valor = input("Nuevo nombre: ")
                    micursor.execute("UPDATE Cursos SET NombreCurso = ? WHERE IDCurso = ?", (valor, id_curso))
                    print("Nombre preparado.")

                case "2":
                    valor = input("Nueva descripción: ")
                    micursor.execute("UPDATE Cursos SET Descripcion = ? WHERE IDCurso = ?", (valor, id_curso))
                    print("Descripción preparada.")

                case "3":
                    try:
                        # Usamos Decimal para mayor precisión con el tipo MONEY
                        entrada = input("Nuevo precio ")
                        valor = Decimal(entrada) 
                        micursor.execute("UPDATE Cursos SET PrecioxHora = ? WHERE IDCurso = ?", (valor, id_curso))
                        print(f"Precio de {valor} preparado.")
                    except Exception as e:
                        print("Error: Formato de precio inválido.")

                case "4":
                    valor = input("Nuevo tipo de curso: ")
                    micursor.execute("UPDATE Cursos SET TipoCurso = ? WHERE IDCurso = ?", (valor, id_curso))
                    print("Tipo preparado.")

                case "5":
                    conexion.commit()
                    print("\nCambios aplicados permanentemente a la base de datos")
                    break
    except ValueError:
        print("El ID debe ser un número entero.")
    except Exception as e:
        print(f"Ocurrió un error: {e}")
        conexion.rollback()
    finally:
        micursor.close()

#4. Establece la conexión
try:
    conexion = pyodbc.connect(connection_string) 
except Exception as e:
    print("\n \t Ocurrió un error al conectar a SQL Server: \n\n", e)    
# Fin Conexion de BDD
else:
    mostrar_opciones_crud()
    opcion = input("Seleccione una opción 1-5:\t")
    
    while True:
        if opcion == '1':
            #crear_registro(conexion)
            insertar_registros(conexion)
        elif opcion == '2':
            #leer_registros(conexion)
            consultar_registros(conexion)
        elif opcion == '3':
            actualizar_curso_dinamico(conexion)
        elif opcion == '4':
            #eliminar_registro(conexion)
            eliminar_registro(conexion)
        elif opcion == '5':
            print("Saliendo del programa..\n\n.")
            break
        else:
            print("Opción no válida.")   
            break
        
        mostrar_opciones_crud()
        opcion = input("Seleccione una opción 1-5:\t")
finally:
    print("Conexion Cerrada: \n")
