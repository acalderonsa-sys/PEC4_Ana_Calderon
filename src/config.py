"""
Módulo de configuración del proyecto.
Se definen las variables globales que se utilizan en el proyecto.

Args:
    NOM_ALUMNE : str
    DATE_TIME: str
"""

from datetime import datetime

NOM_ALUMNE  = "Ana_Calderon"
DATE_TIME = datetime.now().strftime("%Y%m%d_%H%M%S")
