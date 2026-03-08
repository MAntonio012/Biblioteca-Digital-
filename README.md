# Sistema de Gestión de Biblioteca Digital

## Descripción

Este proyecto consiste en el desarrollo de un **sistema de gestión de biblioteca digital** implementado en Python utilizando el paradigma de **Programación Orientada a Objetos (POO)**.

El sistema permite administrar los libros disponibles en la biblioteca, registrar usuarios, gestionar préstamos y devoluciones de libros, además de realizar búsquedas dentro del catálogo.

El objetivo principal es aplicar diferentes **estructuras de datos de Python** como listas, tuplas, diccionarios y conjuntos para resolver un problema de gestión de información de manera eficiente.

---

## Clases Implementadas

### Libro

Representa un libro dentro de la biblioteca.

Cada libro contiene información como:

- Título
- Autor
- Categoría
- ISBN

El **título y el autor se almacenan en una tupla**, ya que son datos que no cambian una vez creado el libro.

---

### Usuario

Representa a una persona registrada en la biblioteca.

Cada usuario posee:

- Nombre
- ID de usuario único
- Lista de libros actualmente prestados

Los libros prestados se almacenan en una **lista**, lo que permite agregar o eliminar libros fácilmente cuando se realizan préstamos o devoluciones.

---

### Biblioteca

Es la clase principal del sistema y se encarga de administrar:

- Los libros disponibles
- Los usuarios registrados
- Las operaciones de préstamo y devolución

Para gestionar la información se utilizan:

- **Diccionarios** para almacenar los libros utilizando el ISBN como clave.
- **Conjuntos** para garantizar que los IDs de los usuarios sean únicos.

---

## Funcionalidades del Sistema

El sistema incluye las siguientes funciones:

- Añadir libros al catálogo de la biblioteca
- Quitar libros del sistema
- Registrar nuevos usuarios
- Dar de baja usuarios existentes
- Prestar libros a los usuarios
- Devolver libros prestados
- Buscar libros por título
- Buscar libros por autor
- Buscar libros por categoría
- Listar los libros actualmente prestados a un usuario

---

## Pruebas del Sistema

Para comprobar el funcionamiento del programa se realizaron varias pruebas:

- Creación de libros y usuarios
- Registro de usuarios en la biblioteca
- Añadir libros al catálogo
- Realizar préstamos de libros
- Devolver libros prestados
- Buscar libros por diferentes criterios
- Mostrar los libros prestados a un usuario

Estas pruebas permiten verificar que el sistema cumple correctamente con todas las funcionalidades requeridas.

---

## Conclusión

El sistema de gestión de biblioteca digital demuestra la aplicación de la **programación orientada a objetos en Python** junto con el uso adecuado de **estructuras de datos** para organizar y manipular información.

Este tipo de sistema puede servir como base para desarrollar aplicaciones más complejas de gestión de bibliotecas o plataformas digitales de préstamo de libros.