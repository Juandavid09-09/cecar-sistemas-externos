# Sistemas Externos Simulados - CECAR

Este repositorio simula los sistemas institucionales externos que consume el middleware del proyecto final de semestre.

## Sistemas simulados

- Sistema Académico: responde en XML.
- Sistema de Tutorías: responde en JSON.
- Sistema de Bienestar Universitario: responde en JSON.
- Sistema de Gestión Estudiantil: responde en XML.

## Estructura

```txt
.
├── app.py
├── requirements.txt
├── Procfile
└── README.md
```

## Despliegue en Render

Crea un Web Service con estos datos:

```txt
Name: cecar-sistemas-externos
Root Directory: vacío, porque este repo ya tiene app.py en la raíz
Runtime: Python 3
Build Command: pip install -r requirements.txt
Start Command: gunicorn app:app
```

Este servicio no necesita variables de entorno.

## Endpoints

```txt
GET /
GET /health
GET /sistema-academico/estudiantes/2026001
GET /sistema-tutorias/tutores?programa=SIS
GET /sistema-bienestar/alertas/2026001
GET /sistema-gestion-estudiantil/programas/SIS
```

## Pruebas rápidas

Cuando Render te entregue la URL, prueba:

```txt
https://TU-SERVICIO.onrender.com/health
```

Después prueba:

```txt
https://TU-SERVICIO.onrender.com/sistema-academico/estudiantes/2026001
```

Debe responder XML.

Luego prueba:

```txt
https://TU-SERVICIO.onrender.com/sistema-tutorias/tutores?programa=SIS
```

Debe responder JSON.

## Repositorio relacionado

Este servicio es consumido por el repositorio separado:

```txt
cecar-middleware
```

La URL pública de este servicio se debe poner en Render dentro del middleware como variable:

```txt
MOCK_SYSTEMS_URL=https://TU-SERVICIO.onrender.com
```
