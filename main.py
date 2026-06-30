from app.config.settings import load_settings
from app.usuarios.gestor import GestorUsuarios

def mostrar_menu():
    print("\n" + "="*40)
    print("SISTEMA DE GESTIÓN DE USUARIOS")
    print("="*40)
    print("1. Registrar usuario")
    print("2. Listar usuarios")
    print("3. Buscar usuario")
    print("4. Salir")
    print("="*40)
    return input("Selecciona una opción: ").strip()

def main():
    settings = load_settings()
    gestor = GestorUsuarios()
    
    print(f"\n{settings['APP_NAME']} - Versión {settings['APP_VERSION']}")
    print(f"Usuario administrador: {settings['ADMIN_USER']}")
    
    while True:
        opcion = mostrar_menu()
        
        if opcion == "1":
            print("\n--- Registrar usuario ---")
            nombre = input("Nombre: ").strip()
            email = input("Email: ").strip()
            edad = input("Edad: ").strip()
            
            resultado = gestor.registrar_usuario(nombre, email, edad)
            print(f"\n{resultado}")
        
        elif opcion == "2":
            print("\n--- Listar usuarios ---")
            usuarios = gestor.listar_usuarios()
            if usuarios:
                for usuario in usuarios:
                    print(usuario)
            else:
                print("No hay usuarios registrados.")
        
        elif opcion == "3":
            print("\n--- Buscar usuario ---")
            email = input("Ingresa el email a buscar: ").strip()
            usuario = gestor.buscar_usuario(email)
            if usuario:
                print(usuario)
            else:
                print(f"Usuario con email '{email}' no encontrado.")
        
        elif opcion == "4":
            print("\n¡Hasta luego!")
            break
        
        else:
            print("\nOpción no válida. Intenta de nuevo.")

if __name__ == "__main__":
    main()
