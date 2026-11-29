# Logging | Sistema de Logging Distribuido

Proyecto académico que centraliza eventos de tres servicios simulados mediante HTTP. Un servidor Flask valida el origen de los registros, almacena los eventos en SQLite y permite consultar los logs por rangos de fechas.

## Arquitectura

```mermaid
flowchart TD
    A[AuthService] -->|POST /logs| S[Servidor Flask]
    E[EmailService] -->|POST /logs| S
    P[PaymentService] -->|POST /logs| S
    S --> V[Validar token y datos]
    V --> D[(SQLite)]
    U[Administrador] -->|GET /logs| S
```

## Funcionalidades

- Recepción de un log individual o un lote JSON.
- Autenticación mediante tokens independientes por servicio.
- Comprobación de que el servicio declarado coincide con el token.
- Validación de campos, fechas y niveles de severidad.
- Persistencia de lotes mediante transacciones SQLite.
- Consulta administrativa por fecha de generación o recepción.
- Simulación de eventos con intervalos aleatorios y timeout HTTP de cinco segundos.

## Tecnologías

Python 3, Flask, SQLite3, Requests y JSON. Incluye scripts PowerShell opcionales para iniciar los procesos en Windows.

## Estructura

```text
Logging/
├── servidor/
│   ├── app.py
│   ├── basededatos.py
│   ├── tokensvalidos.py
│   └── logs.db
├── servicios/
│   ├── servicio_autenticacion.py
│   ├── servicio_email.py
│   └── servicio_pagos.py
├── ejecutar_servidor.ps1
├── ejecutar_aut.ps1
├── ejecutar_emails.ps1
├── ejecutar_pagos.ps1
├── requirements.txt
└── README.md
```

## Instalación

Se recomienda Python 3.12.

```bash
git clone https://github.com/victornuneez/Logging.git
cd Logging
python -m venv venv
```

Activar el entorno en PowerShell con `.\venv\Scripts\Activate.ps1` o en Linux/macOS con `source venv/bin/activate`.

```bash
python -m pip install -r requirements.txt
```

### Configuración de tokens

Definir cuatro valores privados, distintos y no vacíos. En la terminal del servidor deben estar disponibles los cuatro; en cada terminal de un simulador basta el token correspondiente. Los valores se transmiten sin el prefijo Token en las variables; el código incorpora ese prefijo en el encabezado HTTP.

Ejemplo en PowerShell (sustituir los valores por claves propias):

```powershell
$env:AUTH_LOG_TOKEN = "clave-privada-auth"
$env:EMAIL_LOG_TOKEN = "clave-privada-email"
$env:PAYMENT_LOG_TOKEN = "clave-privada-pagos"
$env:ADMIN_LOG_TOKEN = "clave-privada-admin"
```

En Linux/macOS:

```bash
export AUTH_LOG_TOKEN="clave-privada-auth"
export EMAIL_LOG_TOKEN="clave-privada-email"
export PAYMENT_LOG_TOKEN="clave-privada-pagos"
export ADMIN_LOG_TOKEN="clave-privada-admin"
```

No reutilizar los tokens históricos publicados en el repositorio.

### Iniciar los procesos

Desde la raíz, con el entorno virtual activado y las variables correspondientes configuradas, ejecutar cada comando en una terminal distinta:

```bash
python servidor/app.py
python servicios/servicio_autenticacion.py
python servicios/servicio_email.py
python servicios/servicio_pagos.py
```

Iniciar primero el servidor. Escucha localmente en http://127.0.0.1:5000. Los simuladores pueden detenerse con Ctrl+C. La base SQLite se encuentra en servidor/logs.db y la tabla se inicializa si no existe.

## Endpoints

| Método | Ruta | Autorización | Función |
| --- | --- | --- | --- |
| GET | / | No requerida | Información del servidor |
| POST | /logs | Token del servicio | Guardar uno o varios logs |
| GET | /logs | Token administrativo | Consultar logs y filtros |

Para enviar un log, usar Content-Type: application/json y Authorization: Token seguido de la clave del servicio correspondiente.

```json
{
  "timestamp": "2026-11-29 09:00:00",
  "service": "AuthService",
  "severity": "INFO",
  "message": "Usuario inició sesión"
}
```

También se admite un array de objetos con esa misma estructura. Cada log del lote debe corresponder al servicio autenticado. Los niveles admitidos son DEBUG, INFO, WARNING, ERROR y CRITICAL.

### Filtros de consulta

| Parámetro | Significado |
| --- | --- |
| timestamp_start | Fecha inicial del evento |
| timestamp_end | Fecha final del evento |
| received_at_start | Fecha inicial de recepción |
| received_at_end | Fecha final de recepción |

Formato: YYYY-MM-DD HH:MM:SS. Los límites son inclusivos y pueden combinarse. Se utilizan fechas locales sin zona horaria.

### Respuestas

201: registros guardados; 200: consulta exitosa; 400: datos o filtros incorrectos; 401: falta autorización; 403: token inválido o permiso insuficiente; 500: error de almacenamiento o consulta.

## Comprobaciones manuales

Con Postman o Thunder Client, enviar un log válido, un lote válido, un lote con un elemento incorrecto, un log con nombre de servicio que no coincida con su token y una consulta con el token administrativo. Comprobar que los registros inválidos no se guardan y que un rango sin coincidencias devuelve una lista vacía.

## Alcance

Proyecto académico local. Los servicios generan eventos ficticios; no autentican usuarios, envían correos ni procesan pagos reales. No incorpora HTTPS, reintentos persistentes, rotación de logs ni observabilidad de producción.

## Autor

Victor Nuñez
