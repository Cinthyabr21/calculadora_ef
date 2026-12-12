"""Aplicación web de la calculadora construida con Flask."""
import math

from flask import Flask, render_template_string, request

from calculadora import OPERACIONES

app = Flask(__name__)

PAGINA = """
<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Calculadora</title>
  <style>
    * { box-sizing: border-box; }
    body { margin: 0; min-height: 100vh; display: grid; place-items: center;
           padding: 16px; background: #dfe7e4; color: #17302b;
           font-family: system-ui, sans-serif; }
    main { width: 100%; max-width: 340px; padding: 24px; background: #24453e;
           border-radius: 20px; color: #fff; }
    h1 { margin: 0 0 16px; font-size: 1.4rem; }
    label { display: block; margin-bottom: 12px; }
    input { width: 100%; margin-top: 4px; padding: 12px; border: 0;
            border-radius: 8px; font-size: 1.2rem; text-align: right; }
    .teclas { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }
    button { padding: 12px; border: 0; border-radius: 8px; cursor: pointer;
             font-size: 1.6rem; background: #f2b84b; color: #17302b; }
    button:hover { background: #ffd07a; }
    input:focus-visible, button:focus-visible { outline: 3px solid #8fd3ff; }
    output { display: block; margin-top: 16px; padding: 14px; border-radius: 8px;
             background: #cfe8c9; color: #17302b; font-size: 1.3rem;
             text-align: right; overflow-wrap: anywhere; }
    output.error { background: #ffd9d2; font-size: 1rem; }
  </style>
</head>
<body>
  <main>
    <h1>Calculadora</h1>
    <form method="post">
      <label>Primer número
        <input name="a" inputmode="decimal" value="{{ a }}" required>
      </label>
      <label>Segundo número
        <input name="b" inputmode="decimal" value="{{ b }}" required>
      </label>
      <div class="teclas">
        {% for clave, (simbolo, _) in operaciones.items() %}
          <button name="operacion" value="{{ clave }}"
                  aria-label="{{ clave }}">{{ simbolo }}</button>
        {% endfor %}
      </div>
    </form>
    {% if error %}<output class="error">{{ error }}</output>{% endif %}
    {% if resultado is not none %}<output>{{ resultado }}</output>{% endif %}
  </main>
</body>
</html>
"""


def convertir_numero(texto):
    """Convierte el texto a número; acepta punto o coma decimal."""
    try:
        numero = float(texto.strip().replace(",", "."))
    except ValueError:
        raise ValueError("Ingrese solo números válidos.") from None
    if not math.isfinite(numero):
        raise ValueError("Ingrese solo números válidos.")
    return numero


@app.route("/", methods=["GET", "POST"])
def inicio():
    """Muestra el formulario y calcula la operación elegida."""
    a = request.form.get("a", "")
    b = request.form.get("b", "")
    resultado = error = None

    if request.method == "POST":
        try:
            operacion = OPERACIONES.get(request.form.get("operacion"))
            if operacion is None:
                raise ValueError("Seleccione una operación.")
            valor = operacion[1](convertir_numero(a), convertir_numero(b))
            if not math.isfinite(valor):
                raise ValueError("El resultado es demasiado grande.")
            resultado = f"{valor:.12g}"
        except ValueError as excepcion:
            error = str(excepcion)

    return render_template_string(
        PAGINA, a=a, b=b, resultado=resultado, error=error,
        operaciones=OPERACIONES,
    )


if __name__ == "__main__":
    # host 0.0.0.0 permite acceder a la app desde fuera de un contenedor Docker
    app.run(host="0.0.0.0", port=5000)
