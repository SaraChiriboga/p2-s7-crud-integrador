import json
import pyodbc

## Clase para gestionar las canciones en la DB de Cenit
class GestorCanciones:

    def __init__(self):
        try:
            # credenciales para la conexion a la base de datos
            with open('config.json', 'r') as creds:
                config = json.load(creds) # carga de credenciales desde json
                server_name = config['server_name']
                database = config['database']
                username = config['username']
                password = config['password']
                driver = config['driver']
            
            # conexion
            self.conn_string = f"DRIVER={{{driver}}};SERVER={server_name};DATABASE={database};UID={username};PWD={password}"
            self.conn = pyodbc.connect(self.conn_string)
        except Exception as e:
            print(f"Error al conectar a la base de datos: {e}")
    
    # metodo para agregar una cancion a la base de datos
    def add_cancion(self):
        try:
            print("\n--- REGISTRAR NUEVA CANCIÓN ---")
            # captura de datos
            id = int(input("ID de la canción: "))
            titulo = input("Título de la canción: ")
            duracion = int(input("Duración en segundos: "))
            es_explicita_input = input("¿Es explícita? (S/N): ").upper()
            es_explicita = 1 if es_explicita_input == 'S' else 0
            id_album = int(input("ID del Álbum al que pertenece: "))
            id_genero = int(input("ID del Género musical: "))
            
            # definicion de estado por defecto, suponiendo que se esta ingresando un album completo
            estado = "Borrador"

            # cursor para ejecutar el sp
            cursor = self.conn.cursor()
        
            # llamada al sp
            sql_call = "{CALL Catalogo.sp_InsertarCancion (?, ?, ?, ?, ?, ?, ?)}"
            valores = (id, titulo, duracion, es_explicita, estado, id_album, id_genero)
            
            cursor.execute(sql_call, valores)
            
            # Confirmar los cambios en la base de datos
            self.conn.commit()
            print("\n>> Canción registrada exitosamente en la base de datos.")

            cursor.close()
        except ValueError:
            print("Error: Ingrese valores numéricos válidos para duración e IDs.")
        except Exception as e:
            print(f"Error al agregar la canción: {e}")
    
    # metodo para eliminar una cancion de la base de datos
    def delete_cancion(self):
        try:
            print("\n--- ELIMINAR CANCIÓN ---")
            id_cancion = int(input("ID de la canción a eliminar: ")) # por id
            
            # cursor para ejecutar el sp
            cursor = self.conn.cursor()
            
            # llamada al sp
            sql_call = "{CALL Catalogo.sp_EliminarCancion (?)}"
            cursor.execute(sql_call, (id_cancion,))
            
            # guardar cambios
            self.conn.commit()
            print("\n>> Canción eliminada exitosamente de la base de datos.")
            cursor.close()
        except ValueError:
            print("Error: Ingrese un valor numérico válido para el ID de la canción.")
        except Exception as e:
            print(f"Error al eliminar la canción: {e}")
    
    # metodo para actualizar una cancion en la base de datos
    def update_cancion(self):
        try:
            print("\n--- ACTUALIZAR CANCIÓN ---")
            # captura de datos
            id_cancion = int(input("ID de la canción a actualizar: "))
            nuevo_titulo = input("Ingrese el nuevo título: ")
            nuevo_estado = input("Ingrese el nuevo estado (Borrador/Programada/Publicada): ")
            
            # cursor para ejecutar el sp
            cursor = self.conn.cursor()
            
            # Llamada al sp 
            sql_call = "{CALL Catalogo.sp_ActualizarCancion (?, ?, ?)}"
            valores = (id_cancion, nuevo_titulo, nuevo_estado)
            
            cursor.execute(sql_call, valores)
            
            # guardar cambios
            self.conn.commit()
            print("\n>> Canción actualizada exitosamente.")
            cursor.close()

        except ValueError:
            print("Error: El ID debe ser un valor numérico.")
        except Exception as e:
            print(f"Error al actualizar la canción: {e}")
            
    # metodo para consultar las canciones en la base de datos por id
    def consultar_canciones_por_id(self):
        try:
            print("\n--- CONSULTAR CANCIÓN ---")
            id_cancion = int(input("ID de la canción a consultar: ")) # por id
            
            # cursor para ejecutar el sp
            cursor = self.conn.cursor()
            
            # llamada al sp
            sql_call = "{CALL Catalogo.sp_ConsultarCancionPorId (?)}"
            cursor.execute(sql_call, (id_cancion,))
            
            # obtener resultados
            resultado = cursor.fetchone()
            if resultado:
                print("\n>> Detalles de la Canción:")
                print(f"ID: {resultado[0]}")
                print(f"Título: {resultado[1]}")
                print(f"Duración: {resultado[2]} segundos")
                print(f"¿Es explícita?: {'Sí' if resultado[3] == 1 else 'No'}")
                print(f"Estado: {resultado[4]}")
                print(f"ID Álbum: {resultado[5]}")
                print(f"ID Género: {resultado[6]}")
            else:
                print("No se encontró una canción con ese ID.")
            
            cursor.close()
        except ValueError:
            print("Error: Ingrese un valor numérico válido para el ID de la canción.")
        except Exception as e:
            print(f"Error al consultar la canción: {e}")
            
    # metodo para consultar todas las canciones en la base de datos
    def consultar_todas_canciones(self):
        try:
            print("\n--- CONSULTAR TODAS LAS CANCIONES ---")
            
            # cursor para ejecutar el sp
            cursor = self.conn.cursor()
            
            # llamada al sp
            sql_call = "{CALL Catalogo.sp_ConsultarCanciones}"
            cursor.execute(sql_call)
            
            # obtener resultados
            resultados = cursor.fetchall()
            if resultados:
                print("\n>> Listado de Canciones:")
                for fila in resultados:
                    # acceso a columnas por indice
                    print(f"ID: {fila[0]} | Título: {fila[1]} | Duración: {fila[2]}s | Estado: {fila[3]}")
            else:
                print("No hay canciones registradas.")
            cursor.close()
        except Exception as e:
            print(f"Error al consultar: {e}")

    def ejecutar_menu(self):
        while True:
            print("\n========================================")
            print("       GESTIÓN DE CANCIONES - CENIT     ")
            print("========================================")
            print("  1. Registrar nueva canción")
            print("  2. Eliminar canción")
            print("  3. Actualizar canción")
            print("  4. Consultar canción por ID")
            print("  5. Consultar todas las canciones")
            print("  6. Salir")
            print("========================================")

            opcion = input("Seleccione una opción: ").strip()

            if opcion == "1":
                self.add_cancion()
            elif opcion == "2":
                self.delete_cancion()
            elif opcion == "3":
                self.update_cancion()
            elif opcion == "4":
                self.consultar_canciones_por_id()
            elif opcion == "5":
                self.consultar_todas_canciones()
            elif opcion == "6":
                print("\nCerrando conexión. ¡Hasta luego!")
                self.conn.close()
                break
            else:
                print("\nOpción no válida. Intente de nuevo.")

if __name__ == "__main__":
    gestor = GestorCanciones()
    gestor.ejecutar_menu()