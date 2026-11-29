"""
Sistema de autenticacion con tokens 
Cada servicio tiene su propio token unico para enviar logs.
"""

# Definimos un diccionario con tokens validos donde la clave es el token y el valor es el nombre del servicio, esto lo hacemos para validar un token y saber a que servico pertenece.
import os

SERVICIOS = {
    "AUTH_LOG_TOKEN": "AuthService",
    "PAYMENT_LOG_TOKEN": "PaymentService",
    "EMAIL_LOG_TOKEN": "EmailService",
    "ADMIN_LOG_TOKEN": "AdminService"
}

def cargar_tokens():
    valores = [os.environ.get(variable, "").strip() for variable in SERVICIOS]
    if not all(valores) or len(set(valores)) != len(valores):
        raise RuntimeError("Configura los cuatro tokens de logging, no vacios y distintos.")
    return {"Token " + valor: servicio for valor, servicio in zip(valores, SERVICIOS.values())}

TOKENS_VALIDOS = cargar_tokens()

#==============
# VALIDAR TOKEN
#==============

# Definimos una funcion para validar tokens
def validar_token(token):

    if not token:
        return None # devolvemos none porque en este caso buscamos algo, no resppondemos a una pregunta.
    
    # Verificamos si el token recibido comienza exactamente igual con la palabra Token y es espacio.
    if not token.startswith("Token "):
        return None
    
    # Buscamos el token recibido en el diccionario de tokens validos que definimos. Si lo encontramos devuelve el nombre del servicio y si no, devuelve none y lo rechaza.
    servicio = TOKENS_VALIDOS.get(token)

    return servicio

# =======================================
# OBTENER TODOS LOS SERVICIOS REGISTRADOS
# =======================================

# Esta funcion devuelve una lista de servicios que tienen tokens validos.
def obtener_servicios():

    # devolvemos una lista con los valores del diccionario que son los nombres de los servicios.
    return list(TOKENS_VALIDOS.values())

