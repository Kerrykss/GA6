from app.usuarios.validaciones import validar_nombre, validar_email, validar_edad

class GestorUsuarios:
    """Clase para gestionar usuarios."""
    
    def __init__(self):
        self.usuarios = []
    
    def registrar_usuario(self, nombre, email, edad):
        """Registra un nuevo usuario con validaciones."""
        # Validar nombre
        es_valido, mensaje = validar_nombre(nombre)
        if not es_valido:
            return f"Error: {mensaje}"
        
        # Validar email
        es_valido, mensaje = validar_email(email)
        if not es_valido:
            return f"Error: {mensaje}"
        
        # Validar si el email ya existe
        if self.buscar_usuario(email):
            return "Error: Este email ya está registrado."
        
        # Validar edad
        es_valido, mensaje = validar_edad(edad)
        if not es_valido:
            return f"Error: {mensaje}"
        
        # Crear usuario
        usuario = {
            "nombre": nombre,
            "email": email,
            "edad": int(edad)
        }
        self.usuarios.append(usuario)
        return f"✓ Usuario '{nombre}' registrado exitosamente."
    
    def listar_usuarios(self):
        """Lista todos los usuarios registrados."""
        return self.usuarios
    
    def buscar_usuario(self, email):
        """Busca un usuario por email."""
        for usuario in self.usuarios:
            if usuario["email"].lower() == email.lower():
                return usuario
        return None
