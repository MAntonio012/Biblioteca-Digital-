# ============================================
# SISTEMA DE GESTIÓN DE BIBLIOTECA DIGITAL
# ============================================

# -------- CLASE LIBRO --------
class Libro:
    def __init__(self, titulo, autor, categoria, isbn):
        # Se usa una TUPLA porque el titulo y el autor no cambiarán
        self.info = (titulo, autor)
        self.categoria = categoria
        self.isbn = isbn

    def obtener_titulo(self):
        return self.info[0]

    def obtener_autor(self):
        return self.info[1]

    def __str__(self):
        return f"Título: {self.info[0]}, Autor: {self.info[1]}, Categoría: {self.categoria}, ISBN: {self.isbn}"


# -------- CLASE USUARIO --------
class Usuario:
    def __init__(self, nombre, id_usuario):
        self.nombre = nombre
        self.id_usuario = id_usuario
        
        # Lista para almacenar libros prestados
        self.libros_prestados = []

    def prestar_libro(self, libro):
        self.libros_prestados.append(libro)

    def devolver_libro(self, libro):
        if libro in self.libros_prestados:
            self.libros_prestados.remove(libro)

    def listar_libros(self):
        if not self.libros_prestados:
            print("No tiene libros prestados.")
        else:
            for libro in self.libros_prestados:
                print(libro)

    def __str__(self):
        return f"Usuario: {self.nombre} | ID: {self.id_usuario}"


# -------- CLASE BIBLIOTECA --------
class Biblioteca:
    def __init__(self):
        
        # Diccionario para libros disponibles
        # ISBN será la clave
        self.libros = {}

        # Diccionario para usuarios
        self.usuarios = {}

        # Conjunto para IDs únicos
        self.ids_usuarios = set()

    # ---------- LIBROS ----------
    def agregar_libro(self, libro):
        if libro.isbn not in self.libros:
            self.libros[libro.isbn] = libro
            print("Libro agregado correctamente.")
        else:
            print("El libro ya existe.")

    def quitar_libro(self, isbn):
        if isbn in self.libros:
            del self.libros[isbn]
            print("Libro eliminado.")
        else:
            print("Libro no encontrado.")

    # ---------- USUARIOS ----------
    def registrar_usuario(self, usuario):
        if usuario.id_usuario not in self.ids_usuarios:
            self.usuarios[usuario.id_usuario] = usuario
            self.ids_usuarios.add(usuario.id_usuario)
            print("Usuario registrado.")
        else:
            print("ID de usuario ya existe.")

    def eliminar_usuario(self, id_usuario):
        if id_usuario in self.usuarios:
            del self.usuarios[id_usuario]
            self.ids_usuarios.remove(id_usuario)
            print("Usuario eliminado.")
        else:
            print("Usuario no encontrado.")

    # ---------- PRÉSTAMOS ----------
    def prestar_libro(self, id_usuario, isbn):
        if id_usuario in self.usuarios and isbn in self.libros:

            usuario = self.usuarios[id_usuario]
            libro = self.libros[isbn]

            usuario.prestar_libro(libro)

            # Se elimina de disponibles
            del self.libros[isbn]

            print("Libro prestado correctamente.")

        else:
            print("Usuario o libro no encontrado.")

    def devolver_libro(self, id_usuario, libro):
        if id_usuario in self.usuarios:

            usuario = self.usuarios[id_usuario]
            usuario.devolver_libro(libro)

            # vuelve al catálogo
            self.libros[libro.isbn] = libro

            print("Libro devuelto.")

        else:
            print("Usuario no encontrado.")

    # ---------- BUSCAR LIBROS ----------
    def buscar_titulo(self, titulo):
        for libro in self.libros.values():
            if libro.obtener_titulo().lower() == titulo.lower():
                print(libro)

    def buscar_autor(self, autor):
        for libro in self.libros.values():
            if libro.obtener_autor().lower() == autor.lower():
                print(libro)

    def buscar_categoria(self, categoria):
        for libro in self.libros.values():
            if libro.categoria.lower() == categoria.lower():
                print(libro)

    # ---------- LISTAR LIBROS DE USUARIO ----------
    def listar_libros_usuario(self, id_usuario):
        if id_usuario in self.usuarios:
            self.usuarios[id_usuario].listar_libros()
        else:
            print("Usuario no encontrado.")


# ============================================
# PRUEBAS DEL SISTEMA
# ============================================

# Crear biblioteca
biblioteca = Biblioteca()

# Crear libros
libro1 = Libro("Cien Años de Soledad", "Gabriel García Márquez", "Novela", "111")
libro2 = Libro("Don Quijote", "Miguel de Cervantes", "Clásico", "222")
libro3 = Libro("Python Básico", "Juan Pérez", "Programación", "333")

# Agregar libros
biblioteca.agregar_libro(libro1)
biblioteca.agregar_libro(libro2)
biblioteca.agregar_libro(libro3)

# Crear usuarios
usuario1 = Usuario("Carlos", "U001")
usuario2 = Usuario("Ana", "U002")

# Registrar usuarios
biblioteca.registrar_usuario(usuario1)
biblioteca.registrar_usuario(usuario2)

# Prestar libro
biblioteca.prestar_libro("U001", "111")

# Listar libros prestados
print("\nLibros prestados a Carlos:")
biblioteca.listar_libros_usuario("U001")

# Devolver libro
biblioteca.devolver_libro("U001", libro1)

# Buscar libro por autor
print("\nBuscar libros por autor:")
biblioteca.buscar_autor("Miguel de Cervantes")

# Buscar por categoría
print("\nBuscar libros por categoría:")
biblioteca.buscar_categoria("Programación")