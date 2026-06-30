import re

usuario = {}

def es_valida_contraseña(contraseña):
    """Valida que la contraseña cumpla los requisitos"""
    if len(contraseña) < 8:
        return False
    if ' ' in contraseña:
        return False
    if not re.search(r'\d', contraseña):
        return False
    if not re.search(r'[a-zA-Z]', contraseña):
        return False
    return True

def añadir_usuario():
    """Opción 1: Ingresar usuario"""
    nombre_de_usuario = input("Ingrese nombre de usuario: ").strip()
    
    if nombre_de_usuario in usuario:
        print("Error: El nombre de usuario ya existe.")
        return
    
    sexo = input("Ingrese sexo (F/M): ").strip().upper()
    if sexo not in ['F', 'M']:
        print("Error: El sexo debe ser F o M.")
        return
    
    contraseña = input("Ingrese contraseña: ").strip()
    if not es_valida_contraseña(contraseña):
        print("Error: La contraseña debe tener mínimo 8 caracteres, al menos 1 número, al menos 1 letra y sin espacios.")
        return
    
    usuario[nombre_de_usuario] = {'sex': sexo, 'password': contraseña}
    print("Usuario ingresado exitosamente.")

def search_user():
    """Opción 2: Buscar usuario"""
    nombre_de_usuario = input("Ingrese nombre de usuario a buscar: ").strip()
    
    if nombre_de_usuario in usuario:
        usua = usuario[nombre_de_usuario]
        print(f"Usuario encontrado:")
        print(f"  Sexo: {usua['sex']}")
        print(f"  Contraseña: {usua['password']}")
    else:
        print("El usuario no se encuentra.")

def delete_user():
    """Opción 3: Eliminar usuario"""
    nombre_de_usuario = input("Ingrese nombre de usuario a eliminar: ").strip()
    
    if nombre_de_usuario in usuario:
        del usuario[nombre_de_usuario]
        print("Usuario eliminado!")
    else:
        print("No se pudo eliminar usuario!")

def main():
    """Función principal"""
    while True:
        print('============================')
        print("\n--- Menú Principal ---")
        print("1.- Ingresar usuario")
        print("2.- Buscar usuario")
        print("3.- Eliminar usuario")
        print("4.- Salir")
        print('============================')
        
        opcion = input("Seleccione una opción: ").strip()
        
        if opcion == '1':
            añadir_usuario()
        elif opcion == '2':
            search_user()
        elif opcion == '3':
            delete_user()
        elif opcion == '4':
            print("¡Hasta luego!")
            break
        else:
            print("Error: Debe seleccionar una opción válida (1-4).")

if __name__ == "__main__":
    main()