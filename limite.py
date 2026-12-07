import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import sympy as sp

import utilidad as ut

def justificar_sustitucion(funcion, x, a, limite):

    try:
        dominio = sp.calculus.util.continuous_domain(
            funcion, x, sp.S.Reals
        )

        if dominio.contains(a) is not sp.true:
            return None

        valor = sp.simplify(funcion.subs(x, a))

        if valor.has(sp.zoo, sp.oo, -sp.oo, sp.nan):
            return None

        if sp.simplify(valor - limite) != 0:
            return None

        explicacion = [
            (
                "texto",
                f"Como la función es continua en "
                f"$x={sp.latex(a)}$, podemos calcular "
                "el límite mediante sustitución directa."
            ),
            (
                "texto",
                "Aplicamos las propiedades de los límites:"
            ),
            (
                "latex",
                rf"\lim_{{x\to {sp.latex(a)}}}f(x)"
                rf"=f({sp.latex(a)})"
            ),
            (
                "texto",
                "Sustituyendo el valor de $x$:"
            ),
            (
                "latex",
                rf"{sp.latex(funcion)}\bigg|_{{x={sp.latex(a)}}}"
                rf"={sp.latex(valor)}"
            ),
            (
                "texto",
                "Por lo tanto, el resultado es:"
            ),
            (
                "latex",
                rf"\boxed{{\lim_{{x\to {sp.latex(a)}}}"
                rf"f(x)={sp.latex(limite)}}}"
            )
        ]

        return explicacion

    except Exception:
        return None


def justificar_factorizacion(funcion, x, a, limite):

    try:
        # Solo trabajamos con límites en puntos finitos
        if a in (sp.oo, -sp.oo):
            return None

        # Obtener numerador y denominador
        numerador, denominador = sp.fraction(
            sp.together(funcion)
        )

        # Comprobar que se obtiene la indeterminación 0/0
        num_a = sp.simplify(numerador.subs(x, a))
        den_a = sp.simplify(denominador.subs(x, a))

        if num_a != 0 or den_a != 0:
            return None

        # Factorizar y simplificar la expresión
        funcion_simplificada = sp.cancel(funcion)

        # Comprobar que la expresión simplificada está definida y es continua en a
        num_s, den_s = sp.fraction(
            sp.together(funcion_simplificada)
        )

        if sp.simplify(den_s.subs(x, a)) == 0:
            return None

        valor = sp.simplify(
            funcion_simplificada.subs(x, a)
        )

        if valor.has(sp.zoo, sp.oo, -sp.oo, sp.nan):
            return None

        if sp.simplify(valor - limite) != 0:
            return None

        # Construir la justificación
        explicacion = [
            (
                "texto",
                "Al sustituir directamente el valor al que tiende x, obtenemos una indeterminación $0/0$."
            ),
            (
                "latex",
                rf"\frac{{{sp.latex(numerador.subs(x, x))}}}"
                rf"{{{sp.latex(denominador.subs(x, x))}}}"
                rf"\bigg|_{{x={sp.latex(a)}}}"
                r"=\frac{0}{0}"
            ),
            (
                "texto",
                "Factorizamos el numerador y el denominador:"
            ),
            (
                "latex",
                rf"{sp.latex(funcion)}"
                rf"={sp.latex(funcion_simplificada)},"
                rf"\qquad x\neq {sp.latex(a)}"
            ),
            (
                "texto",
                "Como ambas expresiones coinciden para los valores de x distintos de a, tienen "
                "el mismo límite cuando x tiende a a."
            ),
            (
                "latex",
                rf"\lim_{{x\to {sp.latex(a)}}}"
                rf"{sp.latex(funcion)}"
                rf"=\lim_{{x\to {sp.latex(a)}}}"
                rf"{sp.latex(funcion_simplificada)}"
            ),
            (
                "texto",
                "Ahora aplicamos sustitución directa a la expresión simplificada:"
            ),
            (
                "latex",
                rf"{sp.latex(funcion_simplificada.subs(x, a))}"
                rf"={sp.latex(limite)}"
            ),
            (
                "texto",
                "Por lo tanto:"
            ),
            (
                "latex",
                rf"\boxed{{\lim_{{x\to {sp.latex(a)}}}"
                rf"f(x)={sp.latex(limite)}}}"
            )
        ]

        return explicacion

    except Exception:
        return None


def justificar_racionalizacion(funcion, x, a, limite):

    try:
        # Solo consideramos límites finitos
        if a in (sp.oo, -sp.oo):
            return None

        # Verificar indeterminación 0/0
        numerador, denominador = sp.fraction(
            sp.together(funcion)
        )

        if (sp.simplify(numerador.subs(x, a)) != 0 or
            sp.simplify(denominador.subs(x, a)) != 0):
            return None

        # Buscar radicales en el numerador
        radicales = numerador.atoms(sp.Pow)

        radicales = [
            r for r in radicales
            if r.exp == sp.Rational(1, 2)
            and r.base.is_polynomial(x)
        ]

        if not radicales:
            return None

        # Seleccionar un radical y construir su conjugado
        radical = radicales[0]

        # Para expresiones de la forma sqrt(A) + B el conjugado es sqrt(A) - B.
        resto = sp.simplify(numerador - radical)

        if not resto.is_Add and resto == 0:
            return None

        conjugado = radical - resto

        # Racionalizar
        nuevo_numerador = sp.expand(
            numerador * conjugado
        )

        nuevo_denominador = sp.expand(
            denominador * conjugado
        )

        nueva_funcion = sp.cancel(
            nuevo_numerador / nuevo_denominador
        )

        # Comprobar que la nueva expresión permite calcular el límite por sustitución directa
        num_nuevo, den_nuevo = sp.fraction(
            sp.together(nueva_funcion)
        )

        if sp.simplify(den_nuevo.subs(x, a)) == 0:
            return None

        valor = sp.simplify(nueva_funcion.subs(x, a))

        if valor.has(sp.zoo, sp.oo, -sp.oo, sp.nan):
            return None

        if sp.simplify(valor - limite) != 0:
            return None

        explicacion = [
            (
                "texto",
                "Al sustituir directamente obtenemos "
                "una indeterminación $0/0$."
            ),
            (
                "texto",
                "Multiplicamos el numerador y el denominador "
                "por el conjugado de la expresión radical."
            ),
            (
                "latex",
                rf"\frac{{{sp.latex(numerador)}}}"
                rf"{{{sp.latex(denominador)}}}"
                rf"\cdot\frac{{{sp.latex(conjugado)}}}"
                rf"{{{sp.latex(conjugado)}}}"
            ),
            (
                "texto",
                "Desarrollamos el producto utilizando "
                "la identidad de diferencia de cuadrados:"
            ),
            (
                "latex",
                rf"\frac{{{sp.latex(nuevo_numerador)}}}"
                rf"{{{sp.latex(nuevo_denominador)}}}"
            ),
            (
                "texto",
                "Simplificamos la expresión y obtenemos:"
            ),
            (
                "latex",
                sp.latex(nueva_funcion)
            ),
            (
                "texto",
                "Ahora podemos aplicar sustitución directa:"
            ),
            (
                "latex",
                rf"\lim_{{x\to {sp.latex(a)}}}"
                rf"f(x)={sp.latex(valor)}"
            ),
            (
                "texto",
                "Por lo tanto:"
            ),
            (
                "latex",
                rf"\boxed{{\lim_{{x\to {sp.latex(a)}}}"
                rf"f(x)={sp.latex(limite)}}}"
            )
        ]

        return explicacion

    except Exception:
        return None

def justificar_mayor_potencia(funcion, x, a, limite):
    try:
        if a not in (sp.oo, -sp.oo):
            return None

        numerador, denominador = sp.fraction(
            sp.together(funcion)
        )

        # Comprobamos que ambas expresiones sean polinomios.
        try:
            pol_num = sp.Poly(numerador, x)
            pol_den = sp.Poly(denominador, x)
        except sp.PolynomialError:
            return None

        if pol_den.is_zero:
            return None

        # Grados de los polinomios.
        grado_num = pol_num.degree()
        grado_den = pol_den.degree()

        # Mayor potencia.
        mayor_grado = max(grado_num, grado_den)

        # Dividimos ambos polinomios entre x^mayor_grado.
        num_dividido = sp.simplify(
            numerador / x**mayor_grado
        )

        den_dividido = sp.simplify(
            denominador / x**mayor_grado
        )

        # Calculamos los límites de las expresiones transformadas.
        lim_num = sp.limit(num_dividido, x, a)
        lim_den = sp.limit(den_dividido, x, a)

        # Calculamos el resultado.
        expresion_transformada = sp.cancel(
            num_dividido / den_dividido
        )

        valor = sp.limit(
            expresion_transformada, x, a
        )

        def coincide(v1, v2):
            try:
                return (
                    v1 == v2
                    or sp.simplify(v1 - v2) == 0
                )
            except Exception:
                return False

        if not coincide(valor, limite):
            return None

        explicacion = [
            ("texto",
             "Identificamos la mayor potencia de x que aparece "
             "en el numerador y en el denominador:"),
            ("latex",
             rf"\text{{Mayor potencia: }}x^{{{mayor_grado}}}"),
            ("texto",
             "Dividimos el numerador y el denominador entre "
             "esa potencia:"),
            ("latex",
             rf"\lim_{{x\to {sp.latex(a)}}}"
             rf"\frac{{{sp.latex(numerador)}}}"
             rf"{{{sp.latex(denominador)}}}"
             rf"="
             rf"\lim_{{x\to {sp.latex(a)}}}"
             rf"\frac{{{sp.latex(num_dividido)}}}"
             rf"{{{sp.latex(den_dividido)}}}"),
            ("texto",
             "Calculamos los límites del numerador y del "
             "denominador por separado:"),
            ("latex",
             rf"\lim_{{x\to {sp.latex(a)}}}"
             rf"{sp.latex(num_dividido)}={sp.latex(lim_num)}"),
            ("latex",
             rf"\lim_{{x\to {sp.latex(a)}}}"
             rf"{sp.latex(den_dividido)}={sp.latex(lim_den)}"),
            ("texto",
             "Aplicando las propiedades de los límites:"),
            ("latex",
             rf"\lim_{{x\to {sp.latex(a)}}}f(x)"
             rf"=\frac{{{sp.latex(lim_num)}}}"
             rf"{{{sp.latex(lim_den)}}}"
             rf"={sp.latex(valor)}"),
            ("texto", "Por lo tanto:"),
            ("latex",
             rf"\boxed{{\lim_{{x\to {sp.latex(a)}}}"
             rf"f(x)={sp.latex(limite)}}}")
        ]

        return explicacion

    except Exception:
        return None

def justificar_producto_cociente(funcion, x, a, limite):

    try:
        # Solo consideramos límites finitos
        if a in (sp.oo, -sp.oo):
            return None

        # Identificar los dos factores
        factores = sp.Mul.make_args(sp.expand(funcion))

        if len(factores) != 2:
            return None

        f, g = factores

        # Calcular los límites de ambos factores
        lim_f = sp.limit(f, x, a)
        lim_g = sp.limit(g, x, a)

        # Comprobar que tenemos 0 * infinito
        if lim_f != 0 or lim_g not in (sp.oo, -sp.oo):
            if lim_g != 0 or lim_f not in (sp.oo, -sp.oo):
                return None

        # Elegir el factor que tiende a cero y el que tiende a infinito
        if lim_f == 0:
            factor_cero = f
            factor_infinito = g
        else:
            factor_cero = g
            factor_infinito = f

        # Transformar el producto en cociente
        nueva_funcion = sp.simplify(
            factor_infinito / (1 / factor_cero)
        )

        # Verificar que el resultado coincide con el límite
        valor = sp.limit(nueva_funcion, x, a)

        if sp.simplify(valor - limite) != 0:
            return None

        explicacion = [
            (
                "texto",
                "Al calcular los límites de los factores, "
                "obtenemos una indeterminación $0\\cdot\\infty$."
            ),
            (
                "latex",
                rf"\lim_{{x\to {sp.latex(a)}}}"
                rf"\left({sp.latex(funcion)}\right)"
            ),
            (
                "texto",
                "Transformamos el producto en un cociente "
                "utilizando la identidad "
                "$f(x)g(x)=\\frac{g(x)}{1/f(x)}$."
            ),
            (
                "latex",
                rf"\lim_{{x\to {sp.latex(a)}}}"
                rf"\frac{{{sp.latex(factor_infinito)}}}"
                rf"{{1/{sp.latex(factor_cero)}}}"
            ),
            (
                "texto",
                "La expresión resultante ya no presenta "
                "la indeterminación $0\\cdot\\infty$. "
                "Calculamos su límite:"
            ),
            (
                "latex",
                rf"\lim_{{x\to {sp.latex(a)}}}"
                rf"\frac{{{sp.latex(factor_infinito)}}}"
                rf"{{1/{sp.latex(factor_cero)}}}"
                rf"={sp.latex(limite)}"
            ),
            (
                "texto",
                "Por lo tanto:"
            ),
            (
                "latex",
                rf"\boxed{{\lim_{{x\to {sp.latex(a)}}}"
                rf"f(x)={sp.latex(limite)}}}"
            )
        ]

        return explicacion

    except Exception:
        return None

def justificar_conjugado(funcion, x, a, limite):
    try:
        if a not in (sp.oo, -sp.oo):
            return None

        if not funcion.is_Add:
            return None

        terminos = sp.Add.make_args(funcion)

        if len(terminos) != 2:
            return None

        radicales = [
            r for r in funcion.atoms(sp.Pow)
            if r.exp == sp.Rational(1, 2)
        ]

        if len(radicales) != 1:
            return None

        radical = radicales[0]
        otro = sp.simplify(funcion - radical)

        # Comprobamos la indeterminación infinito - infinito.
        lim_radical = sp.limit(radical, x, a)
        lim_otro = sp.limit(otro, x, a)

        if lim_radical != sp.oo or lim_otro != -sp.oo:
            return None

        # Construimos el conjugado.
        conjugado = sp.simplify(radical - otro)

        # Obtenemos la diferencia de cuadrados.
        P = radical.base
        Q = -otro

        numerador_nuevo = sp.expand(P - Q**2)

        # Comprobamos que sean polinomios.
        if not P.is_polynomial(x) or not Q.is_polynomial(x):
            return None

        # Cambio de variable para trabajar con t -> +infinito.
        t = sp.Symbol('t', positive=True)

        if a == sp.oo:
            signo = 1
        else:
            signo = -1

        P_t = sp.expand(P.subs(x, signo*t))
        Q_t = sp.expand(Q.subs(x, signo*t))
        num_t = sp.expand(numerador_nuevo.subs(x, signo*t))

        # Calculamos los grados.
        grado_P = sp.Poly(P_t, t).degree()
        grado_Q = sp.Poly(Q_t, t).degree()
        grado_num = sp.Poly(num_t, t).degree()

        # Mayor potencia necesaria.
        potencia = max(
            sp.Rational(grado_P, 2),
            sp.Rational(grado_Q),
            sp.Rational(grado_num)
        )

        if potencia <= 0:
            return None

        # Dividimos entre t**potencia.
        numerador_dividido = sp.simplify(
            num_t / t**potencia
        )

        denominador_dividido = sp.simplify(
            sp.sqrt(P_t / t**(2*potencia))
            + Q_t / t**potencia
        )

        # Calculamos los límites.
        limite_num = sp.limit(numerador_dividido, t, sp.oo)
        limite_den = sp.limit(denominador_dividido, t, sp.oo)

        if (
            limite_den == 0
            or limite_den in (sp.oo, -sp.oo)
            or limite_den.has(sp.nan, sp.zoo)
        ):
            return None

        valor_final = sp.simplify(limite_num / limite_den)

        if sp.simplify(valor_final - limite) != 0:
            return None

        # Expresiones para mostrar.
        funcion_t = sp.simplify(funcion.subs(x, signo*t))
        conjugado_t = sp.simplify(conjugado.subs(x, signo*t))

        explicacion = [
            (
                "texto",
                "Al calcular los límites de los dos términos, "
                "obtenemos una indeterminación $\\infty-\\infty$."
            ),
            (
                "latex",
                rf"\lim_{{x\to {sp.latex(a)}}}"
                rf"\left({sp.latex(funcion)}\right)"
            ),
            (
                "texto",
                "Multiplicamos y dividimos por el conjugado:"
            ),
            (
                "latex",
                rf"\lim_{{x\to {sp.latex(a)}}}"
                rf"\frac{{({sp.latex(funcion)})"
                rf"({sp.latex(conjugado)})}}"
                rf"{{{sp.latex(conjugado)}}}"
            ),
            (
                "texto",
                "Aplicamos la identidad de diferencia de cuadrados:"
            ),
            (
                "latex",
                rf"\lim_{{x\to {sp.latex(a)}}}"
                rf"\frac{{{sp.latex(numerador_nuevo)}}}"
                rf"{{{sp.latex(conjugado)}}}"
            )
        ]

        if a == -sp.oo:
            explicacion.extend([
                (
                    "texto",
                    "Como $x\\to-\\infty$, hacemos el cambio "
                    "de variable $t=-x$, de modo que "
                    "$t\\to+\\infty$."
                ),
                (
                    "latex",
                    rf"\lim_{{t\to\infty}}"
                    rf"\frac{{{sp.latex(num_t)}}}"
                    rf"{{{sp.latex(conjugado_t)}}}"
                )
            ])

        explicacion.extend([
            (
                "texto",
                f"Dividimos el numerador y el denominador "
                f"por $t^{{{sp.latex(potencia)}}}$:"
            ),
            (
                "latex",
                rf"\lim_{{t\to\infty}}"
                rf"\frac{{{sp.latex(numerador_dividido)}}}"
                rf"{{{sp.latex(denominador_dividido)}}}"
            ),
            (
                "texto",
                "Aplicando las propiedades de los límites:"
            ),
            (
                "latex",
                rf"\frac{{{sp.latex(limite_num)}}}"
                rf"{{{sp.latex(limite_den)}}}"
                rf"={sp.latex(valor_final)}"
            ),
            (
                "texto",
                "Por lo tanto:"
            ),
            (
                "latex",
                rf"\boxed{{\lim_{{x\to {sp.latex(a)}}}"
                rf"f(x)={sp.latex(limite)}}}"
            )
        ])

        return explicacion

    except Exception:
        return None

def justificar_limite_notable(funcion, x, a, limite):
    try:
        if a in (sp.oo, -sp.oo):
            return None

        numerador, denominador = sp.fraction(
            sp.together(funcion)
        )

        candidatos = []

        # ------------------------------------------------
        # DETECCIÓN DE PATRONES
        # ------------------------------------------------

        # Seno y tangente
        for nodo in numerador.atoms(sp.sin, sp.tan):
            u = nodo.args[0]

            if sp.simplify(u) == 0:
                continue

            if sp.simplify(numerador - sp.sin(u)) == 0:
                candidatos.append(("seno", u))

            elif sp.simplify(numerador - sp.tan(u)) == 0:
                candidatos.append(("tangente", u))

        # Exponencial
        for nodo in numerador.atoms(sp.exp):
            u = nodo.args[0]

            if sp.simplify(numerador - (sp.exp(u) - 1)) == 0:
                candidatos.append(("exponencial", u))

        # Logaritmo
        for nodo in numerador.atoms(sp.log):
            u = nodo.args[0] - 1

            if sp.simplify(numerador - sp.log(1 + u)) == 0:
                candidatos.append(("logaritmo", u))

        # Coseno
        for nodo in numerador.atoms(sp.cos):
            u = nodo.args[0]

            if sp.simplify(numerador - (1 - sp.cos(u))) == 0:
                candidatos.append(("coseno", u))

        # ------------------------------------------------
        # EVALUACIÓN DE LOS LÍMITES NOTABLES
        # ------------------------------------------------

        for tipo, u in candidatos:

            if sp.limit(u, x, a) != 0:
                continue

            # Seleccionamos el límite notable.
            if tipo == "seno":
                expresion_base = sp.sin(u) / u
                factor_externo = u / denominador
                valor_base = sp.Integer(1)

            elif tipo == "tangente":
                expresion_base = sp.tan(u) / u
                factor_externo = u / denominador
                valor_base = sp.Integer(1)

            elif tipo == "exponencial":
                expresion_base = (sp.exp(u) - 1) / u
                factor_externo = u / denominador
                valor_base = sp.Integer(1)

            elif tipo == "logaritmo":
                expresion_base = sp.log(1 + u) / u
                factor_externo = u / denominador
                valor_base = sp.Integer(1)

            elif tipo == "coseno":

                # Primer límite: (1-cos(u))/u² -> 1/2
                # Segundo límite: (1-cos(u))/u -> 0

                if sp.simplify(denominador - u**2) == 0:
                    expresion_base = (
                        (1 - sp.cos(u)) / u**2
                    )
                    factor_externo = sp.Integer(1)
                    valor_base = sp.Rational(1, 2)

                elif sp.simplify(denominador - u) == 0:
                    expresion_base = (
                        (1 - sp.cos(u)) / u**2
                    )
                    factor_externo = u
                    valor_base = sp.Rational(1, 2)

                else:
                    continue

            # ------------------------------------------------
            # VERIFICACIONES
            # ------------------------------------------------

            factor_externo = sp.simplify(factor_externo)

            if factor_externo.has(
                sp.nan, sp.zoo, sp.oo, -sp.oo
            ):
                continue

            if factor_externo.is_finite is False:
                continue

            # Comprobamos que la factorización sea equivalente.
            reconstruccion = sp.simplify(
                expresion_base * factor_externo
            )

            if sp.simplify(reconstruccion - funcion) != 0:
                continue

            limite_factor = sp.limit(
                factor_externo, x, a
            )

            if limite_factor.has(
                sp.nan, sp.zoo, sp.oo, -sp.oo
            ):
                continue

            if limite_factor.is_finite is False:
                continue

            # Calculamos el resultado.
            valor = sp.simplify(
                valor_base * limite_factor
            )

            if sp.simplify(valor - limite) != 0:
                continue

            # ------------------------------------------------
            # CONSTRUCCIÓN DE LA JUSTIFICACIÓN
            # ------------------------------------------------

            explicacion = [
                (
                    "texto",
                    "Identificamos un límite notable. "
                    "Definimos el argumento auxiliar:"
                ),
                (
                    "latex",
                    rf"u={sp.latex(u)},\qquad "
                    rf"\lim_{{x\to {sp.latex(a)}}}u=0"
                ),
                (
                    "texto",
                    "Reescribimos la expresión para aplicar "
                    "el límite notable:"
                ),
                (
                    "latex",
                    rf"\lim_{{x\to {sp.latex(a)}}}"
                    rf"\left({sp.latex(expresion_base)}\right)"
                    rf"\left({sp.latex(factor_externo)}\right)"
                ),
                (
                    "texto",
                    "Aplicamos el límite notable y las "
                    "propiedades de los límites:"
                ),
                (
                    "latex",
                    rf"{sp.latex(valor_base)}"
                    rf"\cdot {sp.latex(limite_factor)}"
                    rf"={sp.latex(valor)}"
                ),
                (
                    "texto",
                    "Por lo tanto:"
                ),
                (
                    "latex",
                    rf"\boxed{{\lim_{{x\to {sp.latex(a)}}}"
                    rf"f(x)={sp.latex(limite)}}}"
                )
            ]

            return explicacion

        return None

    except Exception:
        return None

def justificar_lhopital(funcion, x, a, limite, direccion="+"):
    try:
        numerador, denominador = sp.fraction(
            sp.together(funcion)
        )

        if denominador == 1:
            return None

        def calcular_limite(expr):
            if a in (sp.oo, -sp.oo):
                return sp.limit(expr, x, a)
            return sp.limit(expr, x, a, dir=direccion)

        def es_infinito(valor):
            return valor in (sp.oo, -sp.oo)

        def es_indeterminacion(num, den):
            lim_num = calcular_limite(num)
            lim_den = calcular_limite(den)

            return (
                (lim_num == 0 and lim_den == 0)
                or (
                    es_infinito(lim_num)
                    and es_infinito(lim_den)
                )
            )

        def coincide(valor, esperado):
            return (
                valor == esperado
                or sp.simplify(valor - esperado) == 0
            )

        # Comprobamos la indeterminación inicial.
        if not es_indeterminacion(numerador, denominador):
            return None

        explicacion = [
            ("texto",
             "Al calcular los límites del numerador y del denominador, "
             "obtenemos una indeterminación de la forma $0/0$ o "
             "$\\infty/\\infty$. Aplicamos la regla de L'Hôpital:"),
            ("latex",
             rf"\lim_{{x\to {sp.latex(a)}}}"
             rf"\frac{{{sp.latex(numerador)}}}"
             rf"{{{sp.latex(denominador)}}}")
        ]

        num_actual = numerador
        den_actual = denominador

        for i in range(5):

            num_derivado = sp.diff(num_actual, x)
            den_derivado = sp.diff(den_actual, x)

            if den_derivado == 0:
                return None

            num_derivado = sp.simplify(num_derivado)
            den_derivado = sp.simplify(den_derivado)

            # Mostramos las derivadas.
            explicacion.extend([
                ("texto",
                 "Derivamos el numerador y el denominador:"),
                ("latex",
                 rf"\lim_{{x\to {sp.latex(a)}}}"
                 rf"\frac{{{sp.latex(num_actual)}}}"
                 rf"{{{sp.latex(den_actual)}}}"
                 rf"="
                 rf"\lim_{{x\to {sp.latex(a)}}}"
                 rf"\frac{{{sp.latex(num_derivado)}}}"
                 rf"{{{sp.latex(den_derivado)}}}")
            ])

            # Si sigue siendo una indeterminación, repetimos.
            if es_indeterminacion(num_derivado, den_derivado):
                num_actual = num_derivado
                den_actual = den_derivado
                continue

            # Simplificamos el cociente de las derivadas.
            cociente = sp.radsimp(
                sp.simplify(num_derivado / den_derivado)
            )

            # Calculamos el límite.
            valor = sp.sympify(calcular_limite(cociente))

            if valor.has(sp.nan, sp.zoo, sp.oo, -sp.oo):
                return None

            if not coincide(valor, limite):
                return None

            # Mostramos la simplificación.
            explicacion.extend([
                ("texto",
                 "Simplificamos el cociente de las derivadas:"),
                ("latex",
                 rf"\lim_{{x\to {sp.latex(a)}}}"
                 rf"\left({sp.latex(cociente)}\right)"),
                ("texto",
                 "Calculamos el límite obtenido:"),
                ("latex",
                 rf"{sp.latex(valor)}"),
                ("texto", "Por lo tanto:"),
                ("latex",
                 rf"\boxed{{\lim_{{x\to {sp.latex(a)}}}"
                 rf"f(x)={sp.latex(limite)}}}")
            ])

            return explicacion

        return None

    except Exception:
        return None

def justificar_finito_infinito(funcion, x, a, limite, direccion="+"):
    try:
        def calcular_limite(expr):
            if a in (sp.oo, -sp.oo):
                return sp.limit(expr, x, a)
            return sp.limit(expr, x, a, dir=direccion)

        def coincide(valor, esperado):
            try:
                return (
                    valor == esperado
                    or sp.simplify(valor - esperado) == 0
                )
            except Exception:
                return False

        def es_finito(valor):
            return (
                valor.is_finite is True
                and valor.is_real is True
            )

        def es_infinito(valor):
            return valor in (sp.oo, -sp.oo)

        # CASO 1: FINITO / INFINITO
        numerador, denominador = sp.fraction(
            sp.together(funcion)
        )

        lim_num = calcular_limite(numerador)
        lim_den = calcular_limite(denominador)

        if es_finito(lim_num) and es_infinito(lim_den):

            valor = sp.S.Zero

            if not coincide(valor, limite):
                return None

            explicacion = [
                ("texto",
                 "Calculamos por separado los límites del numerador "
                 "y del denominador:"),
                ("latex",
                 rf"\lim_{{x\to {sp.latex(a)}}}"
                 rf"{sp.latex(numerador)}={sp.latex(lim_num)}"),
                ("latex",
                 rf"\lim_{{x\to {sp.latex(a)}}}"
                 rf"{sp.latex(denominador)}={sp.latex(lim_den)}"),
                ("texto",
                 "Aplicamos las propiedades de los límites. "
                 "Un número finito dividido entre una cantidad "
                 "que tiende a infinito tiende a cero:"),
                ("latex",
                 rf"\lim_{{x\to {sp.latex(a)}}}f(x)"
                 rf"=\frac{{{sp.latex(lim_num)}}}"
                 rf"{{{sp.latex(lim_den)}}}=0"),
                ("texto", "Por lo tanto:"),
                ("latex",
                 rf"\boxed{{\lim_{{x\to {sp.latex(a)}}}"
                 rf"f(x)={sp.latex(limite)}}}")
            ]

            return explicacion

        # CASO 2: FINITO * INFINITO
        factores = sp.Mul.make_args(sp.factor(funcion))

        if len(factores) == 2:
            f1, f2 = factores

            lim1 = calcular_limite(f1)
            lim2 = calcular_limite(f2)

            if es_finito(lim1) and es_infinito(lim2):
                finito, infinito = f1, f2
                valor_finito, valor_infinito = lim1, lim2

            elif es_finito(lim2) and es_infinito(lim1):
                finito, infinito = f2, f1
                valor_finito, valor_infinito = lim2, lim1

            else:
                return None

            # El factor finito debe ser distinto de cero.
            if valor_finito == 0:
                return None

            resultado = (
                sp.oo if valor_finito > 0
                else -sp.oo
            )

            if valor_infinito == -sp.oo:
                resultado = -resultado

            if not coincide(resultado, limite):
                return None

            explicacion = [
                ("texto",
                 "Separamos los factores y calculamos sus límites:"),
                ("latex",
                 rf"\lim_{{x\to {sp.latex(a)}}}"
                 rf"{sp.latex(finito)}={sp.latex(valor_finito)}"),
                ("latex",
                 rf"\lim_{{x\to {sp.latex(a)}}}"
                 rf"{sp.latex(infinito)}={sp.latex(valor_infinito)}"),
                ("texto",
                 "Aplicamos la propiedad del producto de límites: "
                 "un número finito distinto de cero multiplicado "
                 "por una cantidad que tiende a infinito conserva "
                 "el signo correspondiente:"),
                ("latex",
                 rf"{sp.latex(valor_finito)}"
                 rf"\cdot {sp.latex(valor_infinito)}"
                 rf"={sp.latex(resultado)}"),
                ("texto", "Por lo tanto:"),
                ("latex",
                 rf"\boxed{{\lim_{{x\to {sp.latex(a)}}}"
                 rf"f(x)={sp.latex(limite)}}}")
            ]

            return explicacion

        return None

    except Exception:
        return None

def justificar_acotacion(funcion, x, a, limite):
    try:
        if a not in (sp.oo, -sp.oo):
            return None

        numerador, denominador = sp.fraction(
            sp.together(funcion)
        )

        if denominador == 0:
            return None

        def calcular_limite(expr):
            return sp.limit(expr, x, a)

        def coincide(valor, esperado):
            try:
                return (
                    valor == esperado
                    or sp.simplify(valor - esperado) == 0
                )
            except Exception:
                return False

        def es_finito(valor):
            return valor.is_finite is True

        # Devuelve una cota superior para |expr|,siempre que pueda justificarla.
        def cota_absoluta(expr):
            expr = sp.sympify(expr)

            # Expresión constante respecto de x.
            if not expr.has(x):
                return sp.Abs(expr)

            # Funciones acotadas por 1.
            if expr.func in (sp.sin, sp.cos, sp.tanh):
                return sp.S.One

            # La arcotangente está acotada por pi/2.
            if expr.func == sp.atan:
                return sp.pi / 2

            # Si |u| <= M, entonces exp(u) <= exp(M).
            if expr.func == sp.exp:
                cota_interna = cota_absoluta(expr.args[0])

                if cota_interna is not None:
                    return sp.exp(cota_interna)

                return None

            # Cota de una suma: |u + v| <= |u| + |v|.
            if expr.is_Add:
                cotas = [
                    cota_absoluta(termino)
                    for termino in expr.args
                ]

                if any(c is None for c in cotas):
                    return None

                return sp.Add(*cotas)

            # Cota de un producto.
            if expr.is_Mul:
                cotas = [
                    cota_absoluta(factor)
                    for factor in expr.args
                ]

                if any(c is None for c in cotas):
                    return None

                return sp.Mul(*cotas)

            # Cota de una potencia con exponente entero no negativo.
            if expr.is_Pow:
                base, exponente = expr.args

                if (
                    exponente.is_integer is True
                    and exponente.is_nonnegative is True
                ):
                    cota_base = cota_absoluta(base)

                    if cota_base is not None:
                        return cota_base**exponente

            return None

        # Separamos el numerador en términos.
        terminos = sp.Add.make_args(
            sp.expand(numerador)
        )

        terminos_acotados = []
        resto = sp.S.Zero

        for termino in terminos:
            factores = sp.Mul.make_args(termino)

            factores_acotados = []
            factores_coeficiente = []

            for factor in factores:
                cota = cota_absoluta(factor)

                if cota is not None:
                    factores_acotados.append((factor, cota))
                else:
                    factores_coeficiente.append(factor)

            if factores_acotados:
                coeficiente = sp.Mul(
                    *factores_coeficiente
                )

                cota_producto = sp.Mul(
                    *[c[1] for c in factores_acotados]
                )

                cota_termino = sp.simplify(
                    sp.Abs(coeficiente / denominador)
                    * cota_producto
                )

                lim_cota = calcular_limite(cota_termino)

                if not coincide(lim_cota, 0):
                    return None

                terminos_acotados.append(
                    (termino, cota_termino)
                )

            else:
                resto += termino

        if not terminos_acotados:
            return None

        # Calculamos la parte que no necesita acotación.
        resto = sp.simplify(resto)

        cociente_resto = sp.simplify(
            resto / denominador
        )

        if resto == 0:
            lim_resto = sp.S.Zero
        else:
            lim_resto = calcular_limite(cociente_resto)

        if not es_finito(lim_resto):
            return None

        if not coincide(lim_resto, limite):
            return None

        # Sumamos todas las cotas.
        suma_cotas = sp.Add(
            *[dato[1] for dato in terminos_acotados]
        )

        lim_suma_cotas = calcular_limite(suma_cotas)

        if not coincide(lim_suma_cotas, 0):
            return None

        suma_acotados = sp.Add(
            *[dato[0] for dato in terminos_acotados]
        )

        # Construimos la explicación.
        explicacion = [
            (
                "texto",
                "Separamos la expresión en una parte cuyo límite "
                "podemos calcular directamente y otra que contiene "
                "funciones acotadas:"
            ),
            (
                "latex",
                rf"\frac{{{sp.latex(numerador)}}}"
                rf"{{{sp.latex(denominador)}}}"
                rf"="
                rf"\frac{{{sp.latex(resto)}}}"
                rf"{{{sp.latex(denominador)}}}"
                rf"+"
                rf"\frac{{{sp.latex(suma_acotados)}}}"
                rf"{{{sp.latex(denominador)}}}"
            ),
            (
                "texto",
                "Utilizamos las cotas de las funciones acotadas "
                "y la desigualdad triangular:"
            ),
            (
                "latex",
                rf"\left|"
                rf"\frac{{{sp.latex(suma_acotados)}}}"
                rf"{{{sp.latex(denominador)}}}"
                rf"\right|"
                rf"\leq {sp.latex(suma_cotas)}"
            ),
            (
                "texto",
                "Como la suma de las cotas tiende a cero, "
                "por el teorema del encaje:"
            ),
            (
                "latex",
                rf"\lim_{{x\to {sp.latex(a)}}}"
                rf"\frac{{{sp.latex(suma_acotados)}}}"
                rf"{{{sp.latex(denominador)}}}=0"
            )
        ]

        if resto != 0:
            explicacion.extend([
                (
                    "texto",
                    "Ahora calculamos el límite de la parte restante:"
                ),
                (
                    "latex",
                    rf"\lim_{{x\to {sp.latex(a)}}}"
                    rf"\frac{{{sp.latex(resto)}}}"
                    rf"{{{sp.latex(denominador)}}}"
                    rf"={sp.latex(lim_resto)}"
                )
            ])

        explicacion.extend([
            (
                "texto",
                "Aplicando las propiedades de los límites:"
            ),
            (
                "latex",
                rf"\lim_{{x\to {sp.latex(a)}}}f(x)"
                rf"={sp.latex(lim_resto)}+0"
                rf"={sp.latex(limite)}"
            ),
            (
                "texto",
                "Por lo tanto:"
            ),
            (
                "latex",
                rf"\boxed{{\lim_{{x\to {sp.latex(a)}}}"
                rf"f(x)={sp.latex(limite)}}}"
            )
        ])

        return explicacion

    except Exception:
        return None

def justificar_termino(expr, x, a, direccion="+"):
    """
    Intenta justificar el límite de un término utilizando los métodos ya implementados.
    """

    try:

        if a in (sp.oo, -sp.oo):
            limite = sp.limit(expr, x, a)

        elif direccion in ("+-", "ambos", "bilateral"):
            limite_izq = sp.limit(expr, x, a, dir="-")
            limite_der = sp.limit(expr, x, a, dir="+")

            if limite_izq != limite_der:
                return None, None

            limite = limite_izq

        else:
            limite = sp.limit(expr, x, a, dir=direccion)

        if limite.has(sp.nan, sp.zoo):
            return None, None
        
        # Métodos que ya hemos implementado.
        metodos = [
            justificar_limite_notable,
            justificar_mayor_potencia,
            justificar_conjugado,
            justificar_lhopital,
            justificar_acotacion,
            justificar_finito_infinito,
            justificar_factorizacion,
            justificar_racionalizacion,
            justificar_sustitucion,
        ]

        for metodo in metodos:
            try:
                if metodo == justificar_lhopital:
                    justificacion = metodo(expr, x, a, limite, direccion)
                elif metodo == justificar_acotacion:
                    justificacion = metodo(expr, x, a, limite, direccion)
                else:
                    justificacion = metodo(expr, x, a, limite)
                
                # Fracciones complejas
                if justificacion is None:
                    justificacion = justificar_fraccion_compleja(expr, x, a, limite)

                # Límites infinitos cuando x tiende a un punto finito.
                if justificacion is None:
                    justificacion = justificar_infinito_punto(expr, x, a, limite, direccion)

                if justificacion is not None:
                    return limite, justificacion

            except Exception:
                continue

        return None, None

    except Exception:
        return None, None

def justificar_suma_resta(funcion, x, a, limite, direccion="+"):
    try:
        # Expandimos la expresión para separar sus términos.
        expresion = sp.expand(funcion)

        if not expresion.is_Add:
            return None

        terminos = sp.Add.make_args(expresion)

        if len(terminos) < 2:
            return None

        resultados = []
        justificaciones = []

        # Justificamos cada término individualmente.
        for termino in terminos:

            limite_termino, justificacion = justificar_termino(
                termino, x, a, direccion
            )

            if justificacion is None:
                return None

            # Para aplicar la propiedad de la suma, cada límite debe ser finito.
            if limite_termino.is_finite is not True:
                return None

            resultados.append(limite_termino)
            justificaciones.append(
                (termino, limite_termino, justificacion)
            )

        # Sumamos los límites obtenidos.
        resultado = sp.simplify(sum(resultados))

        # Comprobamos que coincida con el límite original.
        if sp.simplify(resultado - limite) != 0:
            return None

        explicacion = [
            (
                "texto",
                "Descomponemos la expresión en una suma "
                "de términos y calculamos sus límites "
                "individualmente:"
            ),
            (
                "latex",
                rf"\lim_{{x\to {sp.latex(a)}}}"
                rf"\left({sp.latex(expresion)}\right)"
            )
        ]

        # Incorporamos las justificaciones parciales.
        for i, (termino, limite_termino, justificacion) in enumerate(
            justificaciones
        ):

            explicacion.append(
                (
                    "texto",
                    f"**Término {i + 1}:**"
                )
            )

            # Evitamos repetir la conclusión individual que utiliza la notación f(x).
            if (
                len(justificacion) >= 2
                and justificacion[-2][1] == "Por lo tanto:"
            ):
                justificacion = justificacion[:-2]

            explicacion.extend(justificacion)

        # Combinamos los límites.
        explicacion.extend([
            (
                "texto",
                "Como todos los límites individuales existen "
                "y son finitos, podemos aplicar la propiedad "
                "de la suma de límites:"
            ),
            (
                "latex",
                rf"\lim_{{x\to {sp.latex(a)}}}"
                rf"\left({sp.latex(expresion)}\right)"
                rf"="
                + "+".join(
                    sp.latex(v) for v in resultados
                )
                + rf"={sp.latex(resultado)}"
            ),
            (
                "texto",
                "Por lo tanto:"
            ),
            (
                "latex",
                rf"\boxed{{\lim_{{x\to {sp.latex(a)}}}"
                rf"f(x)={sp.latex(limite)}}}"
            )
        ])

        return explicacion

    except Exception:
        return None

def justificar_producto_compuesto(
    funcion, x, a, limite, direccion="+"
):
    try:
        if not funcion.is_Mul:
            return None

        factores = sp.Mul.make_args(funcion)

        if len(factores) < 2:
            return None

        resultados = []
        justificaciones = []

        # Justificamos cada factor.
        for factor in factores:

            limite_factor, justificacion = justificar_termino(
                factor, x, a, direccion
            )

            if justificacion is None:
                return None

            # Para utilizar la propiedad del producto,
            # exigimos que todos los límites sean finitos.
            if limite_factor.is_finite is not True:
                return None

            resultados.append(limite_factor)

            justificaciones.append(
                (factor, limite_factor, justificacion)
            )

        # Multiplicamos los límites.
        resultado = sp.simplify(
            sp.Mul(*resultados)
        )

        if sp.simplify(resultado - limite) != 0:
            return None

        explicacion = [
            (
                "texto",
                "Descomponemos la expresión en un producto "
                "de factores y calculamos sus límites "
                "individualmente:"
            ),
            (
                "latex",
                rf"\lim_{{x\to {sp.latex(a)}}}"
                rf"\left({sp.latex(funcion)}\right)"
            )
        ]

        # Incorporamos las justificaciones parciales.
        for i, (factor, limite_factor, justificacion) in enumerate(
            justificaciones
        ):

            explicacion.append(
                (
                    "texto",
                    f"**Factor {i + 1}:**"
                )
            )

            # Evitamos repetir la conclusión individual.
            justificacion = list(justificacion)

            if (
                len(justificacion) >= 2
                and justificacion[-2][0] == "texto"
                and "Por lo tanto" in justificacion[-2][1]
            ):
                justificacion = justificacion[:-2]

            explicacion.extend(justificacion)

        # Aplicamos la propiedad del producto.
        explicacion.extend([
            (
                "texto",
                "Como todos los límites individuales existen "
                "y son finitos, podemos aplicar la propiedad "
                "del producto de límites:"
            ),
            (
                "latex",
                rf"\lim_{{x\to {sp.latex(a)}}}"
                rf"\left({sp.latex(funcion)}\right)"
                rf"="
                + r"\cdot".join(
                    sp.latex(v) for v in resultados
                )
                + rf"={sp.latex(resultado)}"
            ),
            (
                "texto",
                "Por lo tanto:"
            ),
            (
                "latex",
                rf"\boxed{{\lim_{{x\to {sp.latex(a)}}}"
                rf"f(x)={sp.latex(limite)}}}"
            )
        ])

        return explicacion

    except Exception:
        return None

def justificar_fraccion_compleja(funcion, x, a, limite):
    try:
        numerador, denominador = sp.fraction(
            sp.together(funcion)
        )

        # Simplificamos algebraicamente la fracción.
        expresion_simplificada = sp.cancel(
            numerador / denominador
        )

        if sp.simplify(
            expresion_simplificada - funcion
        ) != 0:
            return None

        num_valor = numerador.subs(x, a)
        den_valor = denominador.subs(x, a)

        # La sustitución directa debe estar definida.
        if den_valor == 0:
            return None

        valor = sp.simplify(num_valor / den_valor)

        if sp.simplify(valor - limite) != 0:
            return None

        explicacion = [
            (
                "texto",
                "Simplificamos algebraicamente la fracción "
                "compleja, reuniendo las expresiones del "
                "numerador y del denominador:"
            ),
            (
                "latex",
                rf"\frac{{{sp.latex(numerador)}}}"
                rf"{{{sp.latex(denominador)}}}"
            ),
            (
                "texto",
                "Ahora podemos aplicar la sustitución directa, "
                "ya que el denominador no se anula en el punto:"
            ),
            (
                "latex",
                rf"\frac{{{sp.latex(num_valor)}}}"
                rf"{{{sp.latex(den_valor)}}}"
                rf"={sp.latex(valor)}"
            ),
            (
                "texto",
                "Por lo tanto:"
            ),
            (
                "latex",
                rf"\boxed{{\lim_{{x\to {sp.latex(a)}}}"
                rf"f(x)={sp.latex(limite)}}}"
            )
        ]

        return explicacion

    except Exception:
        return None

def justificar_infinito_punto(
    funcion, x, a, limite, direccion="+"
):
    try:
        # Este método es exclusivamente para puntos finitos.
        if a in (sp.oo, -sp.oo):
            return None

        a = sp.sympify(a)

        if a.is_finite is not True:
            return None

        numerador, denominador = sp.fraction(
            sp.together(funcion)
        )

        def calcular_limite_lateral(expr, lado):
            return sp.limit(expr, x, a, dir=lado)

        def coincide(v1, v2):
            try:
                return (
                    v1 == v2
                    or sp.simplify(v1 - v2) == 0
                )
            except Exception:
                return False

        # Determinamos qué lados debemos estudiar.
        if direccion in ("+-", "ambos", "bilateral"):
            lados = ["-", "+"]
            es_bilateral = True
        elif direccion in ("-", "+"):
            lados = [direccion]
            es_bilateral = False
        else:
            return None

        resultados = []

        for lado in lados:
            lim_num = calcular_limite_lateral(
                numerador, lado
            )
            lim_den = calcular_limite_lateral(
                denominador, lado
            )

            # El numerador debe tender a un valor finito distinto de cero.
            if lim_num.is_finite is not True:
                return None

            if coincide(lim_num, 0):
                return None

            # El denominador debe tender a cero.
            if not coincide(lim_den, 0):
                return None

            lim_cociente = calcular_limite_lateral(
                funcion, lado
            )

            # Nos interesan los límites infinitos.
            if lim_cociente not in (sp.oo, -sp.oo):
                return None

            resultados.append(
                (lado, lim_num, lim_den, lim_cociente)
            )

        # Para un límite bilateral, ambos lados deben coincidir y ser el mismo infinito.
        if es_bilateral:
            limite_izquierdo = resultados[0][3]
            limite_derecho = resultados[1][3]

            if limite_izquierdo != limite_derecho:
                return None

            resultado = limite_izquierdo

        else:
            resultado = resultados[0][3]

        if resultado != limite:
            return None

        explicacion = []

        explicacion.append((
            "texto",
            "Al sustituir directamente, obtenemos una "
            "expresión cuyo numerador tiende a un valor "
            "finito distinto de cero y cuyo denominador "
            "tiende a cero. Estudiamos los límites laterales:"
        ))

        for lado, lim_num, lim_den, lim_cociente in resultados:

            signo = "+" if lado == "+" else "-"

            explicacion.extend([
                (
                    "texto",
                    "Por la " + (
                        "derecha:" if lado == "+"
                        else "izquierda:"
                    )
                ),
                (
                    "latex",
                    rf"\lim_{{x\to {sp.latex(a)}^{signo}}}"
                    rf"{sp.latex(numerador)}"
                    rf"={sp.latex(lim_num)}"
                ),
                (
                    "latex",
                    rf"\lim_{{x\to {sp.latex(a)}^{signo}}}"
                    rf"{sp.latex(denominador)}=0"
                ),
                (
                    "texto",
                    "Por tanto, el cociente tiene el siguiente "
                    "comportamiento:"
                ),
                (
                    "latex",
                    rf"\lim_{{x\to {sp.latex(a)}^{signo}}}"
                    rf"\frac{{{sp.latex(numerador)}}}"
                    rf"{{{sp.latex(denominador)}}}"
                    rf"={sp.latex(lim_cociente)}"
                )
            ])

        if es_bilateral:
            explicacion.append((
                "texto",
                "Como los límites laterales coinciden, "
                "el límite bilateral existe en los reales "
                "extendidos y es:"
            ))

        explicacion.extend([
            (
                "latex",
                rf"\boxed{{\lim_{{x\to {sp.latex(a)}}}"
                rf"f(x)={sp.latex(resultado)}}}"
            )
        ])

        return explicacion

    except Exception:
        return None

def ejecutar_limites():
    st.header("Límites")
    st.write("Introduce una función y el valor al que se aproxima x.")

    # INGRESAR FUNCIÓN
    funcion_texto = st.text_input("Función f(x)", value = "sin(x)/x", key = "funcion_limite")

    # ELEGIR HACIA DÓNDE SE APROXIMA x
    a_texto = st.text_input("Valor de a (al que x se aproxima)", value = "0")

    try:
        if a_texto.strip().lower() == "inf":
            a = sp.oo
        elif a_texto.strip().lower() == "-inf":
            a = -sp.oo
        else:
            a = sp.sympify(a_texto)

            # Verificar que sea un número real y finito
            if a.is_real is not True or a.is_finite is not True:
                st.error("Introduce un número real finito, inf o -inf.")
                st.stop()

    except (ValueError, TypeError, SyntaxError, sp.SympifyError):
        st.error("Introduce un valor válido, como 2, -3.5, pi, inf o -inf.")
        st.stop()

    # BOTÓN ANALIZAR
    if st.button("Analizar límite", type = "primary", key = "analizar_limite"):
        try:
            # CONVERTIR TEXTO A EXPRESIÓN DE SYMPY
            x = sp.symbols("x")
            funcion = sp.sympify(funcion_texto)

            # VERIFICAR QUE SOLO APAREZCA x
            if funcion.free_symbols - {x}:
                st.error("La función solamente puede utilizar la variable x.")
                st.stop()

            # MOSTRAR FUNCIÓN
            st.latex(r"f(x) = " + sp.latex(funcion))

            # CASO 1: x → +∞ O x → -∞
            if a == sp.oo or a == -sp.oo:
                # CALCULAR LÍMITE
                with st.spinner("Calculando el límite..."):
                    limite = sp.limit(funcion, x, a)

                # MOSTRAR RESULTADO
                st.subheader("Límite en infinito")
                st.latex(r"\lim_{x\to " + sp.latex(a) + r"} f(x) = " + sp.latex(limite))

                # INTERPRETACIÓN

                if limite == sp.oo:
                    st.success("La función crece sin límite.")
                elif limite == -sp.oo:
                    st.success("La función decrece sin límite.")
                elif isinstance(limite, sp.AccumBounds):
                    st.warning("El límite no existe.")

                    st.info("La función presenta un comportamiento oscilatorio cuando x tiende a infinito.")
                    st.latex(r"\text{Valores de acumulación: }" + sp.latex(limite))

                elif limite.is_finite is True:
                    st.success("La función se aproxima a un valor finito.")
                else:
                    st.warning("No se pudo determinar simbólicamente el comportamiento del límite.")

                # FUNCIÓN NUMÉRICA
                f = sp.lambdify(x, funcion, modules = ["numpy"])

                st.subheader("Justificación matemática")

                # Combinación de sumas y restas
                justificacion = justificar_suma_resta(funcion, x, a, limite)

                # Limite notable
                if justificacion is None:
                    justificacion = justificar_limite_notable(funcion, x, a, limite)

                # División por la mayor potencia
                if justificacion is None:
                    justificacion = justificar_mayor_potencia(funcion, x, a, limite)

                # Conjugado para indeterminaciones infinito - infinito
                if justificacion is None:
                    justificacion = justificar_conjugado(funcion, x, a, limite)

                # Finito / infinito y finito * infinito
                if justificacion is None:
                    justificacion = justificar_finito_infinito(funcion, x, a, limite)

                # Justificación por acotación y teorema del encaje
                if justificacion is None:
                    justificacion = justificar_acotacion(funcion, x, a, limite)

                # L' Hopital
                if justificacion is None:
                    justificacion = justificar_lhopital(funcion, x, a, limite)

                # Mostrar la justificación
                if justificacion is not None:

                    for tipo, contenido in justificacion:

                        if tipo == "texto":
                            st.markdown(contenido)

                        elif tipo == "latex":
                            st.latex(contenido)

                else:
                    st.info(
                        "No se encontró una justificación por sustitución directa para este límite."
                    )

                # ELEGIR INTERVALO
                xmin, xmax, ultimo_x = ut.encontrar_intervalo_infinito(f, limite, 1 if a == sp.oo else -1)
                valores_x = np.linspace(xmin, xmax, 3000)

                # TABLA DE APROXIMACIÓN
                st.subheader("Aproximación paso a paso")
                st.write("Observamos qué ocurre con f(x) cuando |x| crece cada vez más.")

                # Valores dependen de la velocidad de convergencia hacia el límite.
                valores_aproximacion = ut.generar_puntos_tabla_infinito(f, limite, ultimo_x, 1 if a == sp.oo else -1)

                datos = []

                for valor in valores_aproximacion:
                    if a == sp.oo:
                        x_valor = valor
                    else:
                        x_valor = -valor

                    try:
                        with np.errstate(divide = "ignore", invalid = "ignore", over = "ignore"):
                            y_valor = float(f(x_valor))
                    except Exception:
                        y_valor = np.nan

                    datos.append({
                        "x": ut.quitar_ceros(x_valor),
                        "f(x)": (ut.quitar_ceros(y_valor) if np.isfinite(y_valor) else "No definido")
                    })

                st.dataframe(datos, use_container_width = True, hide_index = True)

                # GRÁFICA
                st.subheader("Gráfica")

                # EVALUAR FUNCIÓN

                with np.errstate(divide = "ignore", invalid = "ignore", over = "ignore"):
                    valores_y = np.asarray(f(valores_x), dtype = float)

                if valores_y.ndim == 0:
                    valores_y = np.full_like(valores_x, valores_y.item())

                valores_y = np.broadcast_to(valores_y, valores_x.shape).astype(float, copy = True)

                valores_y[~np.isfinite(valores_y)] = np.nan

                # ELIMINAR VALORES EXTREMADAMENTE GRANDES PARA QUE LA GRÁFICA SEA LEGIBLE

                valores_y[np.abs(valores_y) > 1e6] = np.nan

                # DETECTAR OSCILACIÓN

                es_oscilatoria = isinstance(limite, sp.AccumBounds)

                if not es_oscilatoria:
                    valores_finitos = valores_y[np.isfinite(valores_y)]

                    if valores_finitos.size >= 50:
                        ultimos = valores_finitos[-500:]
                        diferencias = np.diff(ultimos)
                        escala = max(np.max(np.abs(ultimos)), 1.0)
                        tolerancia = 1e-8 * escala
                        diferencias[np.abs(diferencias) < tolerancia] = 0
                        signos = np.sign(diferencias)
                        signos = signos[signos != 0]

                        if signos.size >= 5:
                            cambios = np.sum(signos[1:] != signos[:-1])

                            amplitud = (np.max(ultimos) - np.min(ultimos))

                            if (cambios >= 4 and amplitud > tolerancia):
                                es_oscilatoria = True

                if es_oscilatoria:
                    st.info("La función continúa oscilando cuando x tiende a infinito.")

                # CREAR GRÁFICA
                fig, ax = plt.subplots(figsize = (10, 5))
                ax.plot(valores_x, valores_y, label = "f(x)")

                # LÍNEA DEL LÍMITE
                if limite not in (sp.oo, -sp.oo):
                    try:
                        limite_num = float(sp.N(limite))

                        ax.axhline(
                            limite_num,
                            color = "green",
                            linestyle = ":",
                            linewidth = 1,
                            label = (f"Límite = " f"{ut.quitar_ceros(limite_num)}")
                        )
                    except Exception:
                        pass

                # EJE X
                ax.axhline(0, color = "black", linewidth = 0.7)

                # CONFIGURACIÓN
                ax.set_xlim(xmin, xmax)
                ax.set_xlabel("x")
                ax.set_ylabel("f(x)")
                ax.set_title("Comportamiento de f(x) " f"cuando x → {sp.latex(a)}")
                ax.grid(True, alpha = 0.3)
                ax.legend()

                st.pyplot(fig)
                plt.close(fig)

            # CASO 2: x → a, CON a FINITO
            else:
                # CALCULAR LÍMITES LATERALES
                with st.spinner("Analizando el comportamiento de la función..."):
                    limite_izquierdo = sp.limit(funcion, x, a, dir = "-")
                    limite_derecho = sp.limit(funcion, x, a, dir = "+")
                    limite = sp.limit(funcion, x, a)

                # MOSTRAR LÍMITES LATERALES
                col1, col2 = st.columns(2)

                with col1:
                    st.subheader("Límite por la izquierda")
                    st.latex(r"\lim_{x\to " + sp.latex(a) + r"^-} f(x)" r" = " + sp.latex(limite_izquierdo))

                with col2:
                    st.subheader("Límite por la derecha")
                    st.latex(r"\lim_{x\to " + sp.latex(a) + r"^+} f(x)" r" = " + sp.latex(limite_derecho))

                # DETECCIÓN DEL TIPO DE COMPORTAMIENTO
                es_infinito_izq = (limite_izquierdo in (sp.oo, -sp.oo))
                es_infinito_der = (limite_derecho in (sp.oo, -sp.oo))

                # CASO 1: ASÍNTOTA VERTICAL
                if (es_infinito_izq or es_infinito_der):
                    st.error(f"Se detectó una asíntota " f"vertical en x = {a}")
                    tipo_grafica = "asintota"

                # CASO 2: LÍMITES LATERALES IGUALES
                elif sp.simplify(limite_izquierdo - limite_derecho) == 0:
                    limite_finito = limite
                    try:
                        valor_a = funcion.subs(x, a)
                    except Exception:
                        valor_a = sp.nan

                    # COMPROBAR DISCONTINUIDAD REMOVIBLE
                    es_indefinido = (valor_a.has(sp.zoo) or valor_a.has(sp.oo) or valor_a.has(-sp.oo) or valor_a.has(sp.nan))

                    coincide = False

                    if not es_indefinido:
                        try:
                            coincide = (sp.simplify(valor_a - limite_finito) == 0)
                        except Exception:
                            coincide = False

                    if not coincide:
                        st.warning("Se detectó una discontinuidad removible.")
                        st.write("El límite existe y es finito, pero la función no coincide con el límite en x = a.")

                        st.latex(r"\lim_{x\to " + sp.latex(a) + r"} f(x) = " + sp.latex(limite_finito))

                        tipo_grafica = "removible"

                    # FUNCIÓN CONTINUA
                    else:
                        st.success("La función es continua en el punto analizado.")
                        st.latex(r"\lim_{x\to " + sp.latex(a) + r"} f(x) = " + sp.latex(limite_finito))
                        tipo_grafica = "continua"

                # CASO 3: LÍMITES LATERALES DIFERENTES
                else:
                    st.warning("Los límites laterales son diferentes. Por lo tanto, el límite bilateral no existe.")
                    st.latex(r"\lim_{x\to " + sp.latex(a) + r"} f(x)" r"\quad\text{no existe}")
                    tipo_grafica = "diferentes"

                # FUNCIÓN NUMÉRICA
                f = sp.lambdify(x, funcion, modules = ["numpy"])

                # JUSTIFICACIÓN DEL LÍMITE
                if tipo_grafica in ("continua", "removible", "diferentes", "asintota"):

                    st.subheader("Justificación matemática")

                    justificacion = None

                    # CASO 1: ASÍNTOTA VERTICAL
                    if tipo_grafica == "asintota":

                        explicaciones = []

                        # Límite por la izquierda
                        if limite_izquierdo in (sp.oo, -sp.oo):

                            just_izq = justificar_infinito_punto(
                                funcion, x, a, limite_izquierdo, "-"
                            )

                            if just_izq is not None:
                                explicaciones.append(
                                    ("texto", "**Estudio por la izquierda:**")
                                )
                                explicaciones.extend(just_izq)

                        # Límite por la derecha
                        if limite_derecho in (sp.oo, -sp.oo):

                            just_der = justificar_infinito_punto(
                                funcion, x, a, limite_derecho, "+"
                            )

                            if just_der is not None:
                                explicaciones.append(
                                    ("texto", "**Estudio por la derecha:**")
                                )
                                explicaciones.extend(just_der)

                        if explicaciones:
                            justificacion = explicaciones

                    # CASO 2: OTROS TIPOS DE LÍMITES
                    else:
                        justificacion = justificar_suma_resta(
                            funcion, x, a, limite
                        )

                    # Limite notable
                    if justificacion is None:
                        justificacion = justificar_limite_notable(funcion, x, a, limite)
                    
                    # Sustitución directa
                    if justificacion is None:
                        justificacion = justificar_sustitucion(funcion, x, a, limite)

                    # Factorización
                    if justificacion is None:
                        justificacion = justificar_factorizacion(funcion, x, a, limite)

                    # Racionalización
                    if justificacion is None:
                        justificacion = justificar_racionalizacion(funcion, x, a, limite)

                    # Transformación de producto en cociente
                    if justificacion is None:
                        justificacion = justificar_producto_cociente(funcion, x, a, limite)

                    # Finito / infinito y finito * infinito
                    if justificacion is None:
                        justificacion = justificar_finito_infinito(funcion, x, a, limite)

                    # L' Hopital
                    if justificacion is None:
                        justificacion = justificar_lhopital(funcion, x, a, limite)

                    # Mostrar la justificación
                    if justificacion is not None:

                        for tipo, contenido in justificacion:

                            if tipo == "texto":
                                st.markdown(contenido)

                            elif tipo == "latex":
                                st.latex(contenido)

                    else:
                        st.info(
                            "No se encontró una justificación por sustitución directa para este límite."
                        )

                # ELEGIR AUTOMÁTICAMENTE EL INTERVALO
                escala = max(1.0, abs(float(a)))
                radio = 0.5 * escala
                xmin = (float(a) - radio)
                xmax = (float(a) + radio)
                izquierda = np.linspace(xmin, float(a) - radio * 1e-5, 2500)
                derecha = np.linspace(float(a) + radio * 1e-5, xmax, 2500)

                # EVALUAR FUNCIÓN
                def evaluar(valores_x):

                    with np.errstate(divide = "ignore", invalid = "ignore", over = "ignore"):
                        valores_y = np.asarray(f(valores_x), dtype = float)

                    if valores_y.ndim == 0:
                        valores_y = np.full_like(valores_x, valores_y.item())

                    valores_y = np.broadcast_to(valores_y, valores_x.shape).astype(float, copy = True)
                    valores_y[~np.isfinite(valores_y)] = np.nan

                    return valores_y

                y_izquierda = evaluar(izquierda)
                y_derecha = evaluar(derecha)

                # OBTENER VALORES PARA LA ESCALA
                valores = np.concatenate([
                    np.abs(y_izquierda[np.isfinite(y_izquierda)]),
                    np.abs(y_derecha[np.isfinite(y_derecha)])
                ])

                if valores.size == 0:
                    st.error("No se encontraron valores que puedan representarse.")
                    st.stop()

                # ESCALA PARA ASÍNTOTA
                if tipo_grafica == "asintota":
                    amplitud = np.percentile(valores, 90)
                    amplitud *= 1.15

                # ESCALA PARA LÍMITES FINITOS
                else:
                    try:
                        limite_num = float(sp.N(limite))
                    except Exception:
                        limite_num = 0.0

                    distancia = np.abs(valores - limite_num)

                    distancia = distancia[np.isfinite(distancia)]

                    if distancia.size > 0:
                        amplitud_vertical = (np.percentile(distancia, 95))
                    else:
                        amplitud_vertical = 1.0

                    amplitud_vertical = max(amplitud_vertical, 0.5)
                    ymin = (limite_num - amplitud_vertical)
                    ymax = (limite_num + amplitud_vertical)

                # CREAR GRÁFICA
                fig, ax = plt.subplots(figsize = (10, 5))

                if tipo_grafica == "asintota":
                    ax.plot(izquierda, y_izquierda, label = "x < a")
                    ax.plot(derecha, y_derecha, label = "x > a")
                    ax.set_ylim(-amplitud, amplitud)

                else:
                    ax.plot(izquierda, y_izquierda, color = "blue", label = "f(x)")
                    ax.plot(derecha, y_derecha, color = "blue")
                    ax.set_ylim(ymin, ymax)

                # LÍNEA x = a
                ax.axvline(float(a), color = "red", linestyle = "--", linewidth = 1, label = f"x = {float(a):g}")

                # LÍNEA HORIZONTAL DEL LÍMITE
                if (tipo_grafica == "continua" or tipo_grafica == "removible"):
                    try:
                        limite_num = float(sp.N(limite))
                        ax.axhline(limite_num, color="green", linestyle=":", linewidth=1,
                            label = ("Límite = " f"{limite_num:g}")
                        )
                    except Exception:
                        pass

                # EJE X
                ax.axhline(0, color="black", linewidth = 0.7)

                # CONFIGURACIÓN
                ax.set_xlim(xmin, xmax)
                ax.set_xlabel("x")
                ax.set_ylabel("f(x)")
                ax.set_title("Comportamiento de f(x) "f"cuando x → {float(a):g}")
                ax.grid(True, alpha = 0.3)
                ax.legend()
                st.pyplot(fig)
                plt.close(fig)

                # APROXIMACIÓN PASO A PASO
                st.subheader("Aproximación paso a paso")
                st.write("Observamos qué ocurre con f(x) cuando x se acerca cada vez más a a.")

                puntos_izquierda = ut.generar_puntos_tabla_finito(f, limite_izquierdo, float(a), "izquierda")
                puntos_derecha = ut.generar_puntos_tabla_finito(f, limite_derecho, float(a), "derecha")

                valores_izquierda = [float(a) - d for d in puntos_izquierda]
                valores_derecha = [float(a) + d for d in puntos_derecha]

                datos_izquierda = []
                datos_derecha = []

                for x_izq in valores_izquierda:
                    try:
                        y_izq = float(f(x_izq))
                    except Exception:
                        y_izq = np.nan

                    datos_izquierda.append({
                        "x": ut.quitar_ceros(x_izq),
                        "f(x)": (ut.quitar_ceros(y_izq) if np.isfinite(y_izq) else "No definido")
                    })

                for x_der in valores_derecha:
                    try:
                        y_der = float(f(x_der))
                    except Exception:
                        y_der = np.nan

                    datos_derecha.append({
                        "x": ut.quitar_ceros(x_der),
                        "f(x)": (ut.quitar_ceros(y_der) if np.isfinite(y_der) else "No definido")
                    })

                col1, col2 = st.columns(2)

                with col1:
                    st.write("**Aproximación por la izquierda**")

                    st.dataframe(
                        datos_izquierda,
                        use_container_width = True,
                        hide_index = True
                    )

                with col2:
                    st.write("**Aproximación por la derecha**")

                    st.dataframe(
                        datos_derecha,
                        use_container_width = True,
                        hide_index = True
                    )

        except Exception as error:
            st.error("No se pudo analizar la función. Revisa que esté escrita correctamente.")