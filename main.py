import pyodbc
import tkinter as tk
from tkinter import messagebox, ttk

# =============================================================
# CONFIGURACIÓN DE LA BASE DE DATOS
# =============================================================
datos_conexion = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=.\\SQLEXPRESS;"
    "DATABASE=SistemaInventarioReal;"
    "Trusted_Connection=yes;"
)


# =============================================================
# FUNCIONES LÓGICAS (CONEXIÓN Y SQL)
# =============================================================

def guardar_producto():
    """Captura los datos de los campos visuales y los inserta en SQL Server."""
    nombre = entrada_nombre.get()
    precio_texto = entrada_precio.get()
    stock_texto = entrada_stock.get()

    if not nombre or not precio_texto or not stock_texto:
        messagebox.showwarning("Campos vacíos", "Por favor, complete todos los campos.")
        return

    try:
        conexion = pyodbc.connect(datos_conexion)
        cursor = conexion.cursor()

        comando_sql = "INSERT INTO Productos (Nombre, Precio, Stock) VALUES (?, ?, ?)"
        cursor.execute(comando_sql, (nombre, float(precio_texto), int(stock_texto)))

        conexion.commit()
        cursor.close()
        conexion.close()

        entrada_nombre.delete(0, tk.END)
        entrada_precio.delete(0, tk.END)
        entrada_stock.delete(0, tk.END)

        messagebox.showinfo("Éxito", f"¡El producto '{nombre}' se guardó correctamente!")
        actualizar_tabla()

    except Exception as e:
        messagebox.showerror("Error SQL", f"No se pudo guardar: {e}")

def actualizar_tabla():
    """Trae los datos de SQL Server y los dibuja en la tabla de la pantalla."""
    for registro in tabla.get_children():
        tabla.delete(registro)

    try:
        conexion = pyodbc.connect(datos_conexion)
        cursor = conexion.cursor()

        cursor.execute("SELECT Id, Nombre, Precio, Stock FROM Productos")
        filas = cursor.fetchall()

        for fila in filas:
            tabla.insert("", tk.END, values=(fila[0], fila[1], f"${fila[2]:.2f}", fila[3]))

        cursor.close()
        conexion.close()
    except Exception as e:
        messagebox.showerror("Error SQL", f"No se pudieron cargar los datos: {e}")

def eliminar_producto():
    """Elimina permanentemente el registro seleccionado de la base de datos."""
    elemento_seleccionado = tabla.selection()

    if not elemento_seleccionado:
        messagebox.showwarning("Selección requerida", "Por favor, seleccione un producto de la tabla para eliminar.")
        return

    valores_fila = tabla.item(elemento_seleccionado)['values']
    id_producto = valores_fila[0]
    nombre_producto = valores_fila[1]

    confirmar = messagebox.askyesno("Confirmar Eliminación",
                                    f"¿Está seguro de que desea eliminar '{nombre_producto}' permanentemente?")

    if confirmar:
        try:
            conexion = pyodbc.connect(datos_conexion)
            cursor = conexion.cursor()

            comando_sql = "DELETE FROM Productos WHERE Id = ?"
            cursor.execute(comando_sql, (id_producto,))

            conexion.commit()
            cursor.close()
            conexion.close()

            messagebox.showinfo("Eliminado", f"El producto '{nombre_producto}' ha sido borrado.")
            actualizar_tabla()

        except Exception as e:
            messagebox.showerror("Error SQL", f"No se pudo eliminar: {e}")

def vender_producto():
    """Resta la cantidad vendida del stock en SQL Server y calcula el total con descuento."""
    elemento_seleccionado = tabla.selection()

    if not elemento_seleccionado:
        messagebox.showwarning("Selección requerida", "Por favor, seleccione un producto de la tabla para vender.")
        return

    cantidad_texto = entrada_cantidad_venta.get()
    if not cantidad_texto:
        messagebox.showwarning("Cantidad requerida", "Por favor, ingrese la cantidad que va a vender.")
        return

    try:
        cantidad_a_vender = int(cantidad_texto)

        valores_fila = tabla.item(elemento_seleccionado)['values']
        id_producto = valores_fila[0]
        nombre_producto = valores_fila[1]
        precio_producto = float(valores_fila[2].replace('$', ''))
        stock_actual = int(valores_fila[3])

        if cantidad_a_vender > stock_actual:
            messagebox.showerror("Stock Insuficiente",
                                 f"No puedes vender {cantidad_a_vender} unidades. Solo quedan {stock_actual} en existencia.")
            return

        total_bruto = precio_producto * cantidad_a_vender

        if total_bruto > 50:
            total_final = total_bruto * 0.90
            mensaje_precio = f"¡Descuento del 10% aplicado!\nTotal original: ${total_bruto:.2f}\nTotal a pagar: ${total_final:.2f}"
        else:
            total_final = total_bruto
            mensaje_precio = f"Total a pagar: ${total_final:.2f}"

        conexion = pyodbc.connect(datos_conexion)
        cursor = conexion.cursor()

        nuevo_stock = stock_actual - cantidad_a_vender
        comando_sql = "UPDATE Productos SET Stock = ? WHERE Id = ?"
        cursor.execute(comando_sql, (nuevo_stock, id_producto))

        conexion.commit()
        cursor.close()
        conexion.close()

        entrada_cantidad_venta.delete(0, tk.END)
        messagebox.showinfo("Venta Exitosa",
                            f"Venta de {cantidad_a_vender}x '{nombre_producto}' procesada.\n\n{mensaje_precio}")
        actualizar_tabla()

    except ValueError:
        messagebox.showerror("Error de formato", "La cantidad de venta debe ser un número entero.")
    except Exception as e:
        messagebox.showerror("Error SQL", f"No se pudo procesar la venta: {e}")


# =============================================================
# INTERFAZ GRÁFICA DE USUARIO (GUI CON TKINTER)
# =============================================================

ventana = tk.Tk()
ventana.title("Sistema de Control de Inventario Real")
ventana.geometry("650x650")  # Aumentado un poco el alto para acomodar todo bien
ventana.config(bg="#f0f0f0")

titulo = tk.Label(ventana, text="CONTROL DE STOCK", font=("Arial", 16, "bold"), bg="#f0f0f0", fg="#333333")
titulo.pack(pady=10)

# Formulario de Registro
formulario = tk.Frame(ventana, bg="#f0f0f0")
formulario.pack(pady=10)

tk.Label(formulario, text="Nombre:", font=("Arial", 10), bg="#f0f0f0").grid(row=0, column=0, padx=5, pady=5, sticky="e")
entrada_nombre = tk.Entry(formulario, width=25, font=("Arial", 10))
entrada_nombre.grid(row=0, column=1, padx=5, pady=5)

# --- CORRECCIÓN DE LA LÍNEA CORTADA ---
tk.Label(formulario, text="Precio ($):", font=("Arial", 10), bg="#f0f0f0").grid(row=1, column=0, padx=5, pady=5, sticky="e")
entrada_precio = tk.Entry(formulario, width=25, font=("Arial", 10))
entrada_precio.grid(row=1, column=1, padx=5, pady=5)

tk.Label(formulario, text="Stock Inicial:", font=("Arial", 10), bg="#f0f0f0").grid(row=2, column=0, padx=5, pady=5, sticky="e")
entrada_stock = tk.Entry(formulario, width=25, font=("Arial", 10))
entrada_stock.grid(row=2, column=1, padx=5, pady=5)

btn_guardar = tk.Button(formulario, text="Guardar Producto", command=guardar_producto, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"))
btn_guardar.grid(row=3, column=0, columnspan=2, pady=10)

# Tabla (Treeview) para mostrar datos
tabla_frame = tk.Frame(ventana)
tabla_frame.pack(pady=10)

tabla = ttk.Treeview(tabla_frame, columns=("ID", "Nombre", "Precio", "Stock"), show="headings", height=8)
tabla.pack(side="left")

tabla.heading("ID", text="ID")
tabla.heading("Nombre", text="Nombre")
tabla.heading("Precio", text="Precio")
tabla.heading("Stock", text="Stock")

tabla.column("ID", width=50, anchor="center")
tabla.column("Nombre", width=200, anchor="w")
tabla.column("Precio", width=100, anchor="center")
tabla.column("Stock", width=80, anchor="center")

# Barra de desplazamiento de la tabla
scroll = ttk.Scrollbar(tabla_frame, orient="vertical", command=tabla.yview)
scroll.pack(side="right", fill="y")
tabla.configure(yscrollcommand=scroll.set)

# Panel de Operaciones (Venta y Eliminación)
operaciones_frame = tk.Frame(ventana, bg="#f0f0f0")
operaciones_frame.pack(pady=10)

tk.Label(operaciones_frame, text="Cantidad a Vender:", font=("Arial", 10), bg="#f0f0f0").grid(row=0, column=0, padx=5, pady=5)
entrada_cantidad_venta = tk.Entry(operaciones_frame, width=10, font=("Arial", 10))
entrada_cantidad_venta.grid(row=0, column=1, padx=5, pady=5)

btn_vender = tk.Button(operaciones_frame, text="Procesar Venta", command=vender_producto, bg="#2196F3", fg="white", font=("Arial", 10, "bold"))
btn_vender.grid(row=0, column=2, padx=5, pady=5)

btn_eliminar = tk.Button(operaciones_frame, text="Eliminar Seleccionado", command=eliminar_producto, bg="#F44336", fg="white", font=("Arial", 10, "bold"))
btn_eliminar.grid(row=1, column=0, columnspan=3, pady=10, sticky="we")

# Cargar los datos por primera vez al abrir el programa
actualizar_tabla()

# Ejecutar aplicación
ventana.mainloop()
