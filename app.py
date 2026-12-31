import bcrypt
from dotenv import load_dotenv
load_dotenv()

# funcion para obtener el hash de la contraseñas
def get_password_hash(password: str) -> str:
    # genera una hash aleatoria
   salt = bcrypt.gensalt()
   hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
   return hashed.decode('utf-8') # devuelve el hash como cadena de texto

def verify_password(plain_password: str, hashed_password: str) -> bool:
    # verifica que la contraseña en texto plano coincide con el hash almacenado
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))

if __name__ == "__main__":
    password = "Prueba12345"
#generar hash de la contraseña
    hashed = get_password_hash(password)
    print(f"Hash Generado: {hashed}")

# verificar la contraseña
is_valid = verify_password("Prueba12345", hashed)
print(f"¿La contraseña es Valida: {is_valid}")
