# --- ETAPA 1: SELECCIÓN DE LA IMAGEN BASE ---
# Toda imagen Docker se construye sobre otra. Esta es la capa fundamental.
# Usamos 'python:3.9-slim', una imagen oficial que contiene un sistema operativo
# Linux Debian mínimo con Python 3.9 preinstalado. 'slim' significa que es una
# versión optimizada en tamaño, ideal para producción.
FROM python:3.9-slim

# --- ETAPA 2: CONFIGURACIÓN DEL ENTORNO DE TRABAJO ---
# Establece el directorio de trabajo por defecto DENTRO del contenedor.
# Si este directorio no existe, se creará.
# A partir de ahora, los comandos como COPY y RUN se ejecutarán en este contexto.
WORKDIR /app

# --- ETAPA 3: INSTALACIÓN DE DEPENDENCIAS (PASO OPTIMIZADO) ---
# Copiamos solo el archivo de requerimientos a nuestro directorio de trabajo (/app).
# Hacemos esto en un paso separado del resto del código para aprovechar el sistema de caché de Docker.
# Docker construye imágenes en capas. Si este archivo no cambia en futuras construcciones,
# Docker reutilizará la capa ya construida de este paso y el siguiente, ahorrando mucho tiempo.
COPY requirements.txt .

# Ejecutamos el instalador de paquetes de Python.
# Le decimos que instale todo lo listado en requirements.txt.
# '--no-cache-dir' es una buena práctica para mantener la imagen final lo más pequeña posible,
# evitando que se guarde la caché de descarga de pip.
RUN pip install --no-cache-dir -r requirements.txt

# --- ETAPA 4: COPIA DEL CÓDIGO DE LA APLICACIÓN ---
# Ahora que las dependencias están instaladas, copiamos el resto de los archivos
# de nuestro proyecto (en este caso, solo app.py) al directorio de trabajo /app.
# El primer '.' se refiere a nuestro directorio local del proyecto.
# El segundo '.' se refiere al directorio de trabajo actual DENTRO del contenedor (/app).
COPY . .

# --- ETAPA 5: EXPOSICIÓN DE PUERTOS Y COMANDO DE ARRANQUE ---
# La instrucción EXPOSE es una forma de documentación. Le informa a Docker (y a los humanos)
# que la aplicación dentro de este contenedor escuchará en el puerto 5000.
# NO publica el puerto en la máquina anfitriona. Eso se hace con el flag -p en 'docker run'.
EXPOSE 5000

# Define el comando por defecto que se ejecutará cuando un contenedor se inicie
# a partir de esta imagen. Se formatea como una lista JSON.
# Esto es equivalente a escribir 'python app.py' en la terminal del contenedor.
CMD ["python", "app.py"]