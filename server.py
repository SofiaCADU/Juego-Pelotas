from flask import Flask, render_template

app = Flask(__name__)

CSS_COLORS = ['red', 'green', 'blue', 'yellow', 'purple', 'orange']

@app.route('/juego')
def juego_default():
    return render_template('juego.html', cantidad = 3, color = 'red')

@app.route('/juego/<int:cantidad>')
def juego_cantidad(cantidad):
    return render_template('juego.html', cantidad=cantidad, color = 'red')

@app.route('/juego/<int:cantidad>/<color>')
def juego_cantidad_color(cantidad, color):
    col = color.lower()
    return render_template('juego.html', cantidad=cantidad, color=col)

if __name__ == '__main__':
    app.run(debug=True)

    
