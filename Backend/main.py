"""
==============================================================================
🚀 Punto de Entrada Principal del Backend (Alias de app.py)
Permite ejecutar el servidor con `python main.py` o `python app.py`
==============================================================================
"""

from app import app
from config import PORT, HOST, DEBUG

if __name__ == '__main__':
    print(f"[INFO] Iniciando servidor modular 'Escribe si puedes' en http://localhost:{PORT}")
    app.run(debug=DEBUG, port=PORT, host=HOST)
