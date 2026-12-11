# Laboratorio 2 - Despliegue en AWS

Aplicación sencilla en Flask (Python) para desplegar en una instancia EC2 con Ubuntu.

## Ejecutar

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 app.py
```

La aplicación escucha en `0.0.0.0:5000`.

- `/` página principal con la información del servidor
- `/salud` responde en JSON si la aplicación está funcionando
