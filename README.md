<<<<<<< HEAD
#  ES-PEC4

**Autor:** Ana Calderón 

**Título del proyecto:** ES-PEC4

## Estructura y organización de carpetas:
```src/
src/
│
├—— main.py
├—— config.py
│
├—— exercises/ -> funciones del proyecto
│       ├—— ex1.py
│       ├—— ex2.py
│       ├—— ex3.py
│       ├—— ex4.py
│       ├—— ex5.py
│       ├—— ex6.py
│       └—— ex7.py
│
├—— data/
│       └—— LaLiga_Matches.csv
│
│
└—— img/
        └—— imágenes de las gráficas
        
tests/ -> test unitario de ejercicio 6
└—— test_ex6.py

screenschots/ -> capturas de pantalla con información
└── capturas de pantalla

doc/ -> Documentación de cada ejercicio
├—— exercises.ex1.html
├—— exercises.ex2.html
├—— exercises.ex3.html
├—— exercises.ex4.html
├—— exercises.ex5.html
├—— exercises.ex6.html
├—— exercises.ex7.html
└── main.html
```
## Instalación del proyecto: 
Creamos un entorno virtual limpio:

    python -m venv venv

Activamos el entorno virtual:
*     Windows: venv\Scripts\activate
*     Linux/Mac: source venv/bin/activate


## Requerimientos:
En el fichero requirements se encuentran todas las librerías utilizadas en este proyecto con su versión.
Para poder instalar las librerías es necesario ejecutar el siguiente comando:
    
    pip install -r requirements.txt 

## Ejecución del proyecto:
El proyecto está diseñado de forma incremental, por lo tanto, cada ejercicio se basa en los anteriores.
Se debe llamar al main desde la carpeta /src.

Los ejercicios pueden ejecutarse de forma progresiva de la siguiente manera:

    python main.py -ex 1
    python main.py -ex 5
    python main.py -ex 3
    ...

En caso de querer llamar a todos los ejercicios sería de la siguiente manera:

    python main.py -ex 7


## Análisis estático (linting):
Se ha comprobado el estilo del código con pylint ejecutando el siguiente comando desde la carpeta src:
   
     pylint src/

Resultado: 9.91/10

## Documentación:
Para generar la documentación con pydoc se han ejecutado los siguientes comandos desde la carpeta /src:

*     python -m pydoc -w exercises.ex1
*     python -m pydoc -w exercises.ex2
*     python -m pydoc -w exercises.ex3
*     python -m pydoc -w exercises.ex4
*     python -m pydoc -w exercises.ex5
*     python -m pydoc -w exercises.ex6
*     python -m pydoc -w exercises.ex7
*     python -m pydoc -w main
La información creada eestá almacenada een la carpeta `doc/`

## Test:
Los tests del proyecto están implementados con `unittest` y se encuentran en la carpeta `tests/`.
Se ha creado un test para el ejercicio 6 para la función fun_total_goals_by_team donde se comprueba:

    - la información de salida sea un número
    - se realice correctamente la suma entre los goles de visitantes y los goles de locales

## Comandos para subir el proyecto a Github:
    git init
    git add .
    git commit -m " "
    git remote add origin https://github.com/acalderonsa-sys/PEC4_Ana_Calderon.git
    git push -u origin main 
