import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import sympy as sp
import scipy.special

import pandas as pd

opciones_N = [
    1, 2, 5, 10, 20, 50, 100, 200, 500,
    1000, 2000, 5000, 10000, 20000, 50000,
    100000, 200000, 500000, 1000000
]

def comparar_con_uno(valor):
    """
    Compara un valor simbólico con 1. Devuelve: 'menor', 'igual', 'mayor' o None.
    """
    try:
        valor = sp.simplify(valor)

        if valor == sp.oo:
            return "mayor"

        diferencia = sp.simplify(valor - 1)

        if diferencia.is_negative:
            return "menor"

        if diferencia.is_zero:
            return "igual"

        if diferencia.is_positive:
            return "mayor"

    except Exception:
        pass

    return None


def justificar_serie_geometrica(termino, n, n0):
    """
    Reconoce series geométricas mediante el cociente a_(n+1)/a_n.
    """
    try:
        if sp.simplify(termino) == 0:
            return "converge", [
                ("texto", "Todos los términos son cero. Por tanto, la serie converge."),
            ]

        razon = sp.simplify(
            termino.subs(n, n + 1) / termino
        )

        # El cociente debe ser constante
        if razon.has(n):
            return None, None

        if razon.has(sp.nan, sp.zoo, sp.oo, -sp.oo):
            return None, None

        razon_absoluta = sp.simplify(sp.Abs(razon))
        comparacion = comparar_con_uno(razon_absoluta)

        if comparacion is None:
            return None, None

        primer_termino = sp.simplify(termino.subs(n, n0))

        justificacion = [
            ("texto", "**Criterio de la serie geométrica:**"),
            ("texto", "Calculamos el cociente entre dos términos consecutivos:"),
            ("latex", r"\frac{a_{n+1}}{a_n} = " + sp.latex(razon)),
            ("texto", "Como el cociente es constante, estamos ante una serie geométrica."),
            ("texto", "Su razón es:"),
            ("latex", r"r = " + sp.latex(razon)),
            ("texto", "La serie geométrica converge absolutamente si y solo si $|r|<1$."),
            ("latex", r"|r| = " + sp.latex(razon_absoluta)),
        ]

        if comparacion == "menor":
            suma = sp.simplify(
                primer_termino / (1 - razon)
            )

            justificacion.extend([
                ("texto", "Como $|r|<1$, la serie geométrica converge absolutamente."),
                ("texto", "Su suma es:"),
                ("latex", r"S = \frac{a_{n_0}}{1-r} = " + sp.latex(suma)),
            ])

            return "converge", justificacion

        justificacion.extend([
            ("texto", "Como $|r|\\geq 1$, la serie geométrica diverge."),
            ("texto", "En este caso, sus términos no tienden a cero, por lo que no puede converger."),
        ])

        return "diverge", justificacion

    except Exception:
        return None, None

def justificar_serie_armonica(termino, n, n0):
    """
    Reconoce la serie armónica 1/n.
    """
    try:
        if sp.simplify(termino - 1/n) != 0:
            return None, None

        justificacion = [
            ("texto", "**Criterio de la serie armónica:**"),
            ("latex", r"\sum_{n=1}^{\infty}\frac{1}{n}"),
            ("texto", "Esta es la serie armónica, cuya divergencia podemos demostrar mediante agrupación de términos."),
            ("texto", "Tomemos un entero $N\\geq n_0$ y consideremos los siguientes términos:"),
            ("latex", r"\sum_{n=N+1}^{2N}\frac{1}{n}"),
            ("texto", "Como todos los términos son positivos y $n\\leq 2N$ en este intervalo, tenemos:"),
            ("latex", r"\sum_{n=N+1}^{2N}\frac{1}{n}"
                     r"\geq \underbrace{\frac{1}{2N}+\cdots+\frac{1}{2N}}_{N\text{ términos}}"
                     r"=\frac{N}{2N}=\frac12"),
            ("texto", "Por tanto, las colas de la serie no pueden hacerse arbitrariamente pequeñas."),
            ("texto", "Tomando $\\varepsilon_0=\\frac12$, no se cumple el criterio de Cauchy para la convergencia."),
            ("latex", r"\boxed{\sum_{n=1}^{\infty}\frac1n\text{ diverge}}"),
        ]

        return "diverge", justificacion

    except Exception:
        return None, None


def justificar_criterio_cociente(termino, n):
    """
    Aplica el criterio del cociente o de D'Alembert.
    """
    try:
        cociente = sp.simplify(
            sp.Abs(
                termino.subs(n, n + 1) / termino
            )
        )

        limite = sp.simplify(
            sp.limit(cociente, n, sp.oo)
        )

        if limite.has(sp.nan, sp.zoo) or limite == -sp.oo:
            return None, None

        comparacion = comparar_con_uno(limite)

        if comparacion is None:
            return None, None

        justificacion = [
            ("texto", "**Criterio del cociente o de D'Alembert:**"),
            ("texto", "Calculamos el cociente entre términos consecutivos y su límite:"),
            ("latex", r"L=\lim_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|"),
            ("latex", r"L=" + sp.latex(limite)),
        ]

        if comparacion == "menor":
            justificacion.extend([
                ("texto", "Como $L<1$, por el criterio del cociente, la serie converge absolutamente."),
            ])
            return "converge", justificacion

        if comparacion == "mayor":
            justificacion.extend([
                ("texto", "Como $L>1$, por el criterio del cociente, la serie diverge."),
            ])
            return "diverge", justificacion

        return None, None

    except Exception:
        return None, None

def justificar_criterio_raiz(termino, n):
    """
    Aplica el criterio de la raíz o de Cauchy.
    """
    try:
        expresion = sp.Abs(termino)**(1/n)

        limite = sp.simplify(
            sp.limit(expresion, n, sp.oo)
        )

        if limite.has(sp.nan, sp.zoo) or limite == -sp.oo:
            return None, None

        comparacion = comparar_con_uno(limite)

        if comparacion is None:
            return None, None

        justificacion = [
            ("texto", "**Criterio de la raíz o de Cauchy:**"),
            ("texto", "Calculamos la raíz n-ésima del valor absoluto del término general:"),
            ("latex", r"L=\lim_{n\to\infty}\sqrt[n]{|a_n|}"),
            ("latex", r"L=" + sp.latex(limite)),
        ]

        if comparacion == "menor":
            justificacion.extend([
                ("texto", "Como $L<1$, por el criterio de la raíz, la serie converge absolutamente."),
            ])
            return "converge", justificacion

        if comparacion == "mayor":
            justificacion.extend([
                ("texto", "Como $L>1$, por el criterio de la raíz, la serie diverge."),
            ])
            return "diverge", justificacion

        return None, None

    except Exception:
        return None, None

def justificar_criterio_integral(termino, n, n0):

    x = sp.Symbol("x", real=True)

    # Convertir el término general en una función continua
    f = sp.simplify(termino.subs(n, x))

    intervalo = sp.Interval(n0, sp.oo)

    try:
        # 1. Comprobar continuidad
        dominio = sp.calculus.util.continuous_domain(
            f, x, sp.S.Reals
        )

        if intervalo.is_subset(dominio) is not True:
            return None, None

        # 2. Comprobar que f(x) >= 0
        conjunto_positivo = sp.solve_univariate_inequality(
            f >= 0, x, relational=False
        )

        if intervalo.is_subset(conjunto_positivo) is not True:
            return None, None

        # 3. Comprobar que f es decreciente
        derivada = sp.simplify(sp.diff(f, x))

        conjunto_decreciente = sp.solve_univariate_inequality(
            derivada <= 0, x, relational=False
        )

        if intervalo.is_subset(conjunto_decreciente) is not True:
            return None, None

        # 4. Calcular la integral impropia
        integral = sp.integrate(f, (x, n0, sp.oo))

        if integral.has(sp.Integral, sp.nan, sp.zoo):
            return None, None

        if integral.is_finite is True:
            estado = "convergente"

        elif integral == sp.oo:
            estado = "divergente"

        else:
            return None, None

        # 5. Construir la justificación
        justificacion = [
            (
                "texto",
                "Aplicamos el **criterio de la integral**."
            ),
            (
                "texto",
                "Definimos la función continua asociada:"
            ),
            (
                "latex",
                rf"f(x)={sp.latex(f)}"
            ),
            (
                "texto",
                "Comprobamos las condiciones del criterio:"
            ),
            (
                "latex",
                rf"f(x)\geq 0,\qquad x\geq {n0}"
            ),
            (
                "latex",
                rf"f'(x)={sp.latex(derivada)}\leq 0,\qquad x\geq {n0}"
            ),
            (
                "texto",
                "Por tanto, la función es positiva, continua y decreciente en el intervalo considerado."
            ),
            (
                "texto",
                "Calculamos la integral impropia:"
            ),
            (
                "latex",
                rf"\int_{{{n0}}}^{{\infty}} {sp.latex(f)}\,dx"
                rf"={sp.latex(integral)}"
            )
        ]

        if estado == "convergente":
            justificacion.append(
                (
                    "texto",
                    "Como la integral impropia converge, "
                    "la serie también converge por el criterio de la integral."
                )
            )
        else:
            justificacion.append(
                (
                    "texto",
                    "Como la integral impropia diverge, "
                    "la serie también diverge por el criterio de la integral."
                )
            )

        return estado, justificacion

    except Exception:
        return None, None

def justificar_criterio_leibniz(termino, n, n0):

    try:
        x = sp.Symbol("x", real=True)

        # Cociente entre términos consecutivos
        razon = sp.simplify(
            termino.subs(n, n + 1) / termino
        )

        intervalo_n = sp.Interval(n0, sp.oo)

        # Comprobar que los signos alternan
        alterna = sp.solve_univariate_inequality(
            razon < 0, n, relational=False
        )

        if intervalo_n.is_subset(alterna) is not True:
            return None, None

        # Calcular la magnitud suponiendo n positivo
        magnitud = sp.simplify(
            sp.sqrt(termino**2)
        )

        b_x = sp.simplify(
            magnitud.subs(n, x)
        )

        b_x = sp.refine(
            b_x,
            sp.Q.positive(x)
        )

        intervalo_x = sp.Interval(n0, sp.oo)

        # Comprobar positividad
        positivo = sp.solve_univariate_inequality(
            b_x > 0, x, relational=False
        )

        if intervalo_x.is_subset(positivo) is not True:
            return None, None

        # Comprobar que es decreciente
        derivada = sp.simplify(sp.diff(b_x, x))

        decreciente = sp.solve_univariate_inequality(
            derivada <= 0, x, relational=False
        )

        if intervalo_x.is_subset(decreciente) is not True:
            return None, None

        # Comprobar límite cero
        limite = sp.limit(b_x, x, sp.oo)

        if limite != 0:
            return None, None

        justificacion = [
            ("texto", "Aplicamos el **criterio de Leibniz** para series alternadas."),
            ("latex", rf"\sum_{{n={n0}}}^{{\infty}} {sp.latex(termino)}"),
            ("texto", "Los términos alternan de signo, pues el cociente entre términos consecutivos es negativo:"),
            ("latex", rf"\frac{{u_{{n+1}}}}{{u_n}}={sp.latex(razon)}<0"),
            ("texto", "Consideramos la magnitud de los términos:"),
            ("latex", rf"a_n={sp.latex(b_x)}"),
            ("texto", "Esta magnitud es positiva y decreciente:"),
            ("latex", rf"a_n>0,\qquad a_n'={sp.latex(derivada)}\leq 0"),
            ("texto", "Además, su límite es cero:"),
            ("latex", rf"\lim_{{n\to\infty}}a_n={sp.latex(limite)}=0"),
            ("texto", "Se cumplen las condiciones del criterio de Leibniz. Por tanto, la serie converge.")
        ]

        return "convergente", justificacion

    except Exception:
        return None, None

def justificar_serie(termino, n, n0):

    criterios = [
        justificar_serie_geometrica,
        justificar_criterio_leibniz,
        justificar_serie_armonica,
        justificar_criterio_cociente,
        justificar_criterio_raiz,
        justificar_criterio_integral
    ]

    for criterio in criterios:
        try:
            if criterio in (
                justificar_criterio_leibniz,
                justificar_serie_armonica,
                justificar_serie_geometrica,
                justificar_criterio_integral
            ):
                estado, justificacion = criterio(termino, n, n0)

            else:
                estado, justificacion = criterio(termino, n)

            if justificacion is not None:
                return estado, justificacion

        except Exception as e:
            continue

    return None, None

def ejecutar_sumas_infinitas():
    st.header("Sumas infinitas")
    st.write("Estudia el comportamiento de una serie mediante sus sumas parciales y observa si parecen converger.")

    # ENTRADAS
    termino_texto = st.text_input("Término general a_n", value = "1/n**2", key = "termino_serie")

    col1, col2 = st.columns(2)

    with col1:
        indice_inicial = st.number_input("Primer índice", value = 1, step = 1, key = "indice_inicial_serie")
    
    with col2:
        N_max = st.selectbox(
            "Último índice N (Solo para la tabla)",
            options = opciones_N,
            index = 6,  # Valor predeterminado: 100
            key = "N_max_serie"
        )
     
    N = int(N_max)

    # VARIABLE SIMBÓLICA
    n = sp.Symbol("n", integer=True)

    if st.button("Analizar serie", type = "primary", key = "analizar_serie"):
        try:

            # INTERPRETAR EL TÉRMINO GENERAL
            termino = sp.sympify(
                termino_texto,
                locals = {"n": n, "pi": sp.pi, "e": sp.E}
            )

            n0 = int(indice_inicial)

            if N < n0:
                st.error("El último índice N debe ser mayor o igual que el primer índice n₀.")
                st.stop()

            # COMPROBAR EL DOMINIO EN TODOS LOS ÍNDICES
            indices = np.arange(n0, N + 1)

            funcion_numerica = sp.lambdify(n, termino, modules = [
                {"factorial": lambda x: scipy.special.factorial(x, exact = False)},
                "numpy"
            ])

            try:
                with np.errstate(divide = "ignore", invalid = "ignore", over = "ignore"):
                    terminos = np.asarray(funcion_numerica(indices.astype(float)))

                    terminos = np.broadcast_to(terminos, indices.shape).astype(float)

                # Identificar índices con valores no finitos
                indices_invalidos = indices[~np.isfinite(terminos)]

                if len(indices_invalidos) > 0:
                    lista_indices = ", ".join(str(int(i)) for i in indices_invalidos[:10])

                    mensaje = (
                        "El término general no está definido "
                        "o produce un valor no finito en "
                        f"los siguientes índices: {lista_indices}."
                    )

                    if len(indices_invalidos) > 10:
                        mensaje += (f" Y otros {len(indices_invalidos) - 10} índices.")

                    st.error(mensaje)
                    st.stop()

            except Exception as error:
                st.error("No se pudo evaluar el término general en todos los índices seleccionados.")
                print(f"Error: {error}")
                st.stop()

            # Solo continuar si todos los términos son finitos
            # A partir de aquí puedes calcular la suma simbólica
            # y las sumas parciales.


            # 1. INTENTAR CALCULAR LA SUMA INFINITA
            resultado = None
            error_simbolico = None

            try:
                resultado = sp.summation(termino, (n, n0, sp.oo))
            except Exception as error:
                error_simbolico = str(error)

            # 2. CALCULAR LOS TÉRMINOS NUMÉRICOS

            with np.errstate(divide = "ignore", invalid = "ignore", over = "ignore"):
                terminos = np.asarray(funcion_numerica(indices.astype(float)))
                terminos = np.broadcast_to(terminos, indices.shape).astype(float)

            # SUMAS PARCIALES
            sumas_parciales = []
            suma_actual = 0.0

            for termino_actual in terminos:
                if not np.isfinite(termino_actual):
                    suma_actual = np.nan
                elif np.isfinite(suma_actual):
                    suma_actual += termino_actual

                sumas_parciales.append(suma_actual)

            sumas_parciales = np.asarray(sumas_parciales)

            # GUARDAR RESULTADOS
            st.session_state["datos_serie"] = {
                "termino_texto": termino_texto,
                "termino": termino,
                "n0": n0,
                "N": N,
                "indices": indices,
                "terminos": terminos,
                "sumas": sumas_parciales,
                "resultado": resultado,
                "error_simbolico": error_simbolico
            }

        except Exception as error:
            st.error(
                "No se pudo interpretar el término general. "
                "Revisa la expresión introducida."
            )
            print(f"Error: {error}")

    # MOSTRAR RESULTADOS FUERA DEL BOTÓN
    datos = st.session_state.get("datos_serie")

    if datos is not None:

        # COMPROBAR SI LAS ENTRADAS SIGUEN SIENDO LAS MISMAS
        if (
            datos["termino_texto"] != termino_texto
            or datos["n0"] != int(indice_inicial)
            or datos["N"] != int(N_max)
        ):
            st.info(
                "Pulsa «Analizar serie» para actualizar "
                "los resultados."
            )
            st.stop()

        termino = datos["termino"]
        indices = datos["indices"]
        terminos = datos["terminos"]
        sumas_parciales = datos["sumas"]
        resultado = datos["resultado"]

        # MOSTRAR LA SERIE
        st.subheader("Serie estudiada")

        st.latex(
            r"\sum_{n=" + str(datos["n0"]) +
            r"}^{\infty} \left(" +
            sp.latex(termino) + r"\right)"
        )

        # JUSTIFICACIÓN DE CONVERGENCIA

        st.subheader("Justificación de convergencia")

        estado, justificacion = justificar_serie(
            termino, n, datos["n0"]
        )

        if justificacion is not None:

            for tipo, contenido in justificacion:

                if tipo == "texto":
                    st.markdown(contenido)

                elif tipo == "latex":
                    st.latex(contenido)

        else:
            st.info(
                "No se encontró un criterio de convergencia "
                "que permita justificar la serie."
            )

        # RESULTADO SIMBÓLICO
        st.subheader("Resultado de la suma infinita")

        if resultado is None:
            st.warning("SymPy no pudo calcular la suma simbólicamente. Esto no significa que la serie diverja.")

        elif resultado.has(sp.Sum):
            st.warning("SymPy dejó una suma sin evaluar. No se ha obtenido un resultado explícito.")

        elif resultado in (sp.nan, sp.zoo, sp.oo, -sp.oo):
            st.warning("El resultado simbólico no es un número real finito. Hay que estudiar la divergencia de la serie.")

        elif resultado.is_finite is True:
            st.success("Se obtuvo un resultado finito.")

            st.latex(
                r"\sum_{n=" + str(datos["n0"]) +
                r" }^{\infty} a_n = " +
                sp.latex(resultado)
            )

            resultado_decimal = sp.N(resultado, 15)

            st.write("**Aproximación decimal:**", str(resultado_decimal))

        else:
            st.info("El resultado simbólico no permite confirmar por sí solo la convergencia de la serie.")

            st.latex(
                r"\text{Resultado de SymPy: }" +
                sp.latex(resultado)
            )

        # TABLA DE SUMAS PARCIALES
        st.subheader("Tabla de sumas parciales")

        # Elegir índices representativos según N
        candidatos = np.array(opciones_N)

        # Conservar los índices que están dentro del intervalo
        indices_mostrar = candidatos[
            (candidatos >= datos["n0"]) &
            (candidatos <= N)
        ]

        # Incluir siempre el primer y último índice
        indices_mostrar = np.unique(np.append(
            indices_mostrar, [datos["n0"], N]
        ))

        # Obtener las posiciones correspondientes en los arreglos
        posiciones = indices_mostrar - datos["n0"]

        tabla = pd.DataFrame({
            "N": indices_mostrar,
            "Término a_N": terminos[posiciones],
            "Suma parcial S_N": sumas_parciales[posiciones]
        })

        st.dataframe(
            tabla,
            hide_index=True,
            use_container_width=True
        )

        # GRÁFICAS
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Término general")

            fig1, ax1 = plt.subplots(figsize=(6, 4))

            ax1.plot(
                indices,
                terminos,
                marker = "o",
                markersize = 3
            )

            ax1.axhline(0, color = "black", linewidth = 0.8)
            ax1.set_xlabel("n")
            ax1.set_ylabel("aₙ")
            ax1.set_title("Términos de la serie")
            ax1.grid(True, alpha=0.3)

            st.pyplot(fig1)
            plt.close(fig1)

        with col2:
            st.subheader("Sumas parciales")

            fig2, ax2 = plt.subplots(figsize = (6, 4))

            ax2.plot(
                indices,
                sumas_parciales,
                marker = "o",
                markersize = 3
            )

            ax2.set_xlabel("N")
            ax2.set_ylabel("S_N")
            ax2.set_title("Comportamiento de las sumas parciales")
            ax2.grid(True, alpha = 0.3)

            st.pyplot(fig2)
            plt.close(fig2)

        # OBSERVACIÓN NUMÉRICA
        valores_finitos = sumas_parciales[
            np.isfinite(sumas_parciales)
        ]

        if len(valores_finitos) >= 5:
            st.subheader("Observación numérica")

            diferencias = np.abs(np.diff(valores_finitos))

            if (len(diferencias) >= 4 and np.all(diferencias[-4:] < 1e-4)):
                st.write("Las últimas sumas parciales varían poco. Esto sugiere estabilización numérica, pero no demuestra la convergencia de la serie.")
            else:
                st.write("Las sumas parciales todavía presentan variaciones apreciables o no muestran una estabilización clara.")