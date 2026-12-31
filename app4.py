import requests
import time

BASE_URL = "http://127.0.0.1:8000"

def print_text(name):
    print(f"\n {name}\n" + "-" * 50)
# 1. Login correcto con admin y acceso a admin
print_text("Prueba 1:Login correcto (admin) y acceso a /admin/")
resp = requests.post(f"{BASE_URL}/token", data={"username": "admin", "password": "admin123"})
if resp.status_code == 200:
  token = resp.json()["access_token"]
  print(token)
  headers = {"Authorization": f"Bearer {token}"}
  amind_respo = requests.get(f"{BASE_URL}/admin/", headers=headers)
  print("Status:", amind_respo.status_code)
  print("Respuesta:", amind_respo.json())
else:
  print("Error al obtener el token:", resp.text)

# Usuario no existente
print_text("Prueba 2:Login con Usuario Inexistente")
resp = requests.post(f"{BASE_URL}/token", data={"username": "noexiste", "password": "123"})
print("Status:", resp.status_code)
print("Respuesta:", resp.json())



