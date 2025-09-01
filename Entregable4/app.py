# Importamos la clase Flask desde la librería flask.
# Flask es un "micro-framework" que nos permite crear aplicaciones web fácilmente.
from flask import Flask

# Creamos una instancia de nuestra aplicación web. La variable __name__
# le dice a Flask dónde buscar recursos como plantillas y archivos estáticos.
app = Flask(__name__)

# Usamos un "decorador" (@app.route) para asociar una URL con una función.
# En este caso, la URL raíz de nuestro sitio ('/') se asocia con la función hello().
@app.route('/')
def hello():
    # Esta función se ejecutará cada vez que un usuario visite la página principal.
    # Devolverá este código HTML como respuesta al navegador.
    return """
    <html>
        <head><title>Mi App en Docker</title></head>
        <body style='font-family: sans-serif; text-align: center; margin-top: 5em;'>
            <h1>¡Hola desde mi contenedor Docker!</h1>
            <p>Esta aplicaci&oacute;n est&aacute; empaquetada con Docker y lista para ser desplegada en Kubernetes.</p>
        </body>
    </html>
    """

# Esta construcción es estándar en Python. Se asegura de que el servidor de desarrollo
# solo se ejecute cuando el script es llamado directamente (y no cuando es importado).
if __name__ == '__main__':
    # Iniciamos la aplicación.
    # host='0.0.0.0' es CRÍTICO. Le dice al servidor que escuche en todas las interfaces de red,
    # lo que permite que Docker exponga el puerto y podamos acceder desde fuera del contenedor.
    # Si no pones esto, por defecto sería 127.0.0.1 y solo sería accesible desde DENTRO del contenedor.
    # port=5000 es el puerto en el que escuchará nuestra aplicación.
    app.run(host='0.0.0.0', port=5000)