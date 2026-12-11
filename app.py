from flask import Flask, jsonify
from datetime import datetime
import socket
import platform

app = Flask(__name__)

visitas = 0


def ip_privada():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "desconocida"


@app.route("/")
def inicio():
    global visitas
    visitas += 1
    ahora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Laboratorio 2 - AWS</title>
  <style>
    body {{ font-family: Arial, sans-serif; background: #232f3e; color: #fff;
           display: flex; justify-content: center; align-items: center;
           min-height: 100vh; margin: 0; }}
    .tarjeta {{ background: #fff; color: #232f3e; padding: 40px; border-radius: 12px;
               max-width: 560px; width: 90%; box-shadow: 0 8px 24px rgba(0,0,0,.3); }}
    h1 {{ color: #ff9900; margin-top: 0; }}
    table {{ width: 100%; border-collapse: collapse; margin-top: 20px; }}
    td {{ padding: 8px; border-bottom: 1px solid #ddd; }}
    td:first-child {{ font-weight: bold; width: 45%; }}
    .ok {{ color: #1d8102; font-weight: bold; }}
  </style>
</head>
<body>
  <div class="tarjeta">
    <h1>Mi aplicación en AWS</h1>
    <p class="ok">La aplicación está desplegada en una instancia EC2 y es accesible desde Internet.</p>
    <table>
      <tr><td>Estudiante</td><td>Laura Camila Peláez</td></tr>
      <tr><td>Curso</td><td>Sistemas Distribuidos e Infraestructura TI</td></tr>
      <tr><td>Servidor (hostname)</td><td>{socket.gethostname()}</td></tr>
      <tr><td>IP privada</td><td>{ip_privada()}</td></tr>
      <tr><td>Sistema operativo</td><td>{platform.system()} {platform.release()}</td></tr>
      <tr><td>Python</td><td>{platform.python_version()}</td></tr>
      <tr><td>Fecha y hora del servidor</td><td>{ahora}</td></tr>
      <tr><td>Visitas</td><td>{visitas}</td></tr>
    </table>
  </div>
</body>
</html>"""


@app.route("/salud")
def salud():
    return jsonify(estado="ok", servidor=socket.gethostname())


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
