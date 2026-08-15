from flask import Flask
import os
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def hello():
    # Muestra el ID del contenedor para verificar el balanceo de carga
    container_id = os.uname()[1]
    fecha = datetime.now().strftime('%d/%m/%Y')
    
    return f"hello world: Dante Alejandro Cordova Molina{fecha}: {container_id}"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)