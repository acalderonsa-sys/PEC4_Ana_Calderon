Autor: Ana Calderón 
Título del proyecto: ES-PEC4
Estructura y organización de carpetas:
src/
│
├── main.py
├── config.py
├── exercises/
│   ├── ex1.py
│   ├── ex2.py
│   ├── ex3.py
│   ├── ex4.py
│   ├── ex5.py
│   ├── ex6.py
│   └── ex7.py
│
├── data/
│   └── LaLiga_Matches.csv
│
└── img/
    └── (gráficas generadas)

instalación del proyecto a partir de requirements.txt, en un entorn venv limpio.
ejecució del proyecto
comprobación del análisis estático (linting)
generación de la documentación
comprobación de los tests
ficheros requirements.txt (incluir sólo las librerías asociadas al proyecto, no es preciso las librerías asociadas al linting, documentación, tests) y LICENCE (licencia bajo la que se distribuye el código, podéis escoger la que queráis).
Comandos para subir el proyecto a Github.


Se ha comprobado el estilo del código con pylint:
pylint src/

Resultado: 9.91/10

