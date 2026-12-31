from jose import jwt
from jose.exceptions import JWTError
from datatime import datetime, timedelta, timezone

SECRET_KEY = "CLAVE SUPER SECRETA"
ALGORITHM = "HS256"

# creacion de tokens
def create_access_token(data: dict, expires_delta: timedelta = None):
    to_encode = data.copy()
    expire = datetime,now(timezone.utc) + (expires_delta or timedelta(minutes=10))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def decode_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError as e:
        raise Exception(f"Toquen Invalido o Expirado: {token}")

if __name__ == '__main__':
    user_data = {"sub": "usuario12345"}
    token = create_access_token(user_data)
    print(f"Token Generado: {token}")
