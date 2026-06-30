import re

def validar_nombre(nombre):
    """Valida que el nombre no esté vacío y tenga al menos 3 caracteres."""
    if not nombre or len(nombre.strip()) == 0:
        return False, "El nombre no puede estar vacío."
    if len(nombre) < 3:
        return False, "El nombre debe tener al menos 3 caracteres."
    return True, "Nombre válido."

def validar_email(email):
    """Valida el formato del email."""
    patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if re.match(patron, email):
        return True, "Email válido."
    return False, "El email no tiene un formato válido."

def validar_edad(edad):
    """Valida que la edad sea un número válido entre 18 y 120."""
    try:
        edad_num = int(edad)
        if edad_num < 18:
            return False, "La edad debe ser mayor o igual a 18 años."
        if edad_num > 120:
            return False, "La edad no puede ser mayor a 120 años."
        return True, "Edad válida."
    except ValueError:
        return False, "La edad debe ser un número válido."
