
from flask import Flask, render_template, request

app = Flask(__name__)

PRECIO_TARRO = 9000

def calcular_descuento(edad):
    if 18 <= edad <= 30:
        return 0.15  # en 15%
    elif edad > 30:
        return 0.25  # en 25%
    else:
        return 0.0  # no tiene descuento


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/compras', methods=['GET', 'POST'])
def compras():
    resultado = {
        'nombre': '',
        'edad': 0,
        'cantidad': 0,
        'total_sin_descuento': 0,
        'total_con_descuento': 0,
        'descuento_porcentaje': 0,
    }

    if request.method == 'POST':
        nombre = request.form.get('nombre')
        edad = int(request.form.get('edad'))
        cantidad = int(request.form.get('cantidad'))

            #Calculamos
        total_sin_descuento = cantidad * PRECIO_TARRO
        descuento_aplicado = calcular_descuento(edad)
        monto_descuento = total_sin_descuento * descuento_aplicado
        total_con_descuento = total_sin_descuento - monto_descuento
        monto_descuento = monto_descuento

        resultado = {
            'nombre': nombre,
            'edad': edad,
            'cantidad': cantidad,
            'total_sin_descuento': total_sin_descuento,
            'total_con_descuento': total_con_descuento,
            'descuento_porcentaje': descuento_aplicado * 100,
            'monto_descuento': monto_descuento
        }


    return render_template('compras.html', resultado=resultado)



@app.route('/sesion', methods=['GET', 'POST'])
def sesion():
    mensaje = None
    if request.method == 'POST':
        usuario = request.form.get('usuario')
        password = request.form.get('password')

        if usuario == 'juan' and password == 'admin':
            mensaje = 'Bienvenido administrador juan'
        elif usuario == 'pepe' and password == 'user':
            mensaje = 'Bienvenido usuario pepe'
        else:
            mensaje = 'Usuario o contraseña incorrecta'

        return render_template('sesion.html', mensaje=mensaje)
    return render_template('sesion.html')

if __name__ == '__main__':
     app.run(debug=True)


