from datetime import datetime, timedelta, timezone
import bcrypt
from fastapi import FastAPI, HTTPException, Depends
from fastapi.security.oauth2 import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import jwt, JWTError
from opentelemetry.context import get_current
from pydantic import BaseModel

SECRET_KEY = "CLAVE SUPER SECRET"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

app = FastAPI()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token") # /Toquen, ruta

# simulacion de bases de datos
fake_user_db = {
    "admin":{
    "username": "admin",
    "email": "ricardoluna@gmail.com",
    "full_name": "Administrador",
    "hashed_password": bcrypt.hashpw("admin123".encode("utf-8"), bcrypt.gensalt()).decode("utf-8"),
    "role": "admin",
    "disabled": False
 },
    "user":{
        "username": "users",
        "email": "user@example.com",
        "full_name": "User",
        "hashed_password": bcrypt.hashpw("user123".encode("utf-8"), bcrypt.gensalt()).decode("utf-8"),
        "role": "user",
        "disabled": False
 }

}

# Modelos de pydantic
class User(BaseModel):
    username: str
    email: str
    full_name: str
    role: str
    disabled: bool

class UserInDB(User):
  hashed_password: str

class Token(BaseModel):
    access_token: str
    token_type: str


def hash_password(password: str) -> str:
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode("utf-8"), salt)
    return hashed.decode("utf-8")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(plain_password.encode("utf-8"), hashed_password.encode("utf-8"))

# Fucnciones de autentificacion
def get_user(db, username: str):
    user_dict = db.get(username)
    if user_dict :
        return UserInDB(**user_dict)

def authenticate_user(db, username: str, password: str):
    user = get_user(fake_user_db, username)
    if not user or not verify_password(password, user.hashed_password):
        return None
    return user

def create_access_token(data: dict, expires_delta: timedelta = None):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (expires_delta or timedelta(minutes=10))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm="HS256")

def decode_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="Token inavalido o Expirado")


  # Crear Depedencias
async def get_current_user(token: str = Depends(oauth2_scheme)) ->User:
        payload = decode_token(token)
        username = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=401, detail="Credenciales Invalidas")
        user = get_user(fake_user_db, username)
        if user is None:
            raise HTTPException(status_code=401, detail="Usuario no creado")
        return user

#verificacion si el usurio cuenta con rol de admin
def check_admin(user: User = Depends(get_current_user)):
    if user.role != "admin":
        raise HTTPException(status_code=403, detail="No tienes Permisos suficientes")
    return user

#edpoints
@app.post("/token", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = authenticate_user(form_data.username, form_data.password)
    if not user:
            raise HTTPException(status_code=401, detail="Incorrecto Usuario o contraseña")
    access_token = create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/admin/")
async def admin_route(current_user: User = Depends(check_admin)):
    return {"msg": f"Hola {current_user.full_name}, Bienvenido al panel del Administrador"}




