INSTRUCCIONES PARA EJECUCION: 

Clonar repositorio: 
abrir terminal y ejecutar 

git clone https://github.com/palacioskevin-cyber/rutas-optimas-grafos.git
cd rutas-optimas-grafos

Instalar dependencias: 

pip install streamlit networkx matplotlib

Ejecutar la aplicacion: 

streamlit run app.py

si el comando anterior no funciona, usar : 

python -m streamlit run app.py 


Abrir en el navegador: 
(se abrira automaticamente o puede ingresar manualmente con el enlace)

Local URL: http://localhost:8501

USO DE APLICACION: 

Selecciona nodo inicial y final para calcular la ruta mas corta
Ejecuta el ciclo optimo (TSP)
Observa la visualizacion del grafo 
Ejecuta pruebas de rendimiento 


POSIBLES ERRORES: 
"No module named" = instalar dependencias con pip 
"streamlit no se reconoce" = usar python -m streamlit run app.py
"app.py no existe" = verificar ubicacion con cd y dir, tiene que mostrar el archivo para saber que es correcto 
