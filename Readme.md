# 🏪 Sistema de Control de Inventario y Ventas (POS) Real

Este proyecto consiste en una aplicación de escritorio interactiva diseñada en Python conectada de forma nativa a una base de datos relacional en Microsoft SQL Server. Permite gestionar de manera completa el ciclo de vida de los productos de un comercio minorista.

## ● Funcionalidades Principales
*   **Conexión Relacional Completa**: Base de datos persistente en SQL Server utilizando la biblioteca `pyodbc`.
*   **Interfaz de Usuario Moderna**: GUI interactiva construida con `Tkinter` y componentes de tablas avanzadas (`Treeview`).
*   **Operaciones CRUD integradas**:
    *   **Registro**: Inserción parametrizada segura contra ataques de inyección SQL.
    *   **Lectura**: Actualización automática de registros en cuadrícula de pantalla al iniciar o procesar cambios.
    *   **Actualización (Ventas)**: Modificación dinámica de stock remanente y cálculo lógico de precios con un 10% de descuento automatizado en compras superiores a $50.
    *   **Eliminación**: Borrado selectivo mediante detección de ID de fila activa con ventanas de doble confirmación.

## ● Tecnologías y Conceptos Empleados
*   **Python 3.x** & **Tkinter GUI**
*   **Microsoft SQL Server 2022**
*   Manejo avanzado de errores (`try/except`), formateo estético de monedas y captura controlada de entradas numéricas.
## ✍️ Autor

* **Axel Dariel** - *Desarrollador del Proyecto* - 
* [AxelDp04](https://github.com/AxelDp04)

---
*Proyecto desarrollado con fines de portafolio profesional.*
