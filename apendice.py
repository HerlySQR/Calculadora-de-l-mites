
import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

def ejecutar_apendice():
    st.header("Apéndice")

    st.write(
        "En esta sección encontrarás definiciones, "
        "propiedades, teoremas y ejemplos de los temas "
        "estudiados en la calculadora."
    )

    # PESTAÑAS PRINCIPALES: ÍNDICE DE TEMAS
    pestanas = st.tabs([
        "Índice",
        "Prefacio",
        "Límites",
        "Derivadas",
        "Integrales",
        "Series"
    ])

    # PESTAÑA ÍNDICE
    with pestanas[0]:
        st.subheader("Índice de contenidos")

        st.markdown("""
        ### 0. Prefacio
        - Funciones reales de variable real
        - Dominio y rango de una función
        - Puntos de acumulación

        ### 1. Límites
        - Definición
        - Límites laterales
        - Límites infinitos
        - Límites al infinito
        - Propiedades de los límites
        - Límites notables
        - Indeterminaciones

        ### 2. Derivadas
        - Definición de derivada
        - Interpretación geométrica
        - Reglas de derivación
        - Derivadas de funciones elementales
        - Relación entre continuidad y derivabilidad
        - Regla de L'Hôpital

        ### 3. Integrales
        - Sumas de Riemann
        - La integral es la inversa de la derivada
        - Teorema fundamental del cálculo
        - Reglas de integración
        - Integrales de funciones elementales
        - Integrales impropias
        - Métodos numéricos de integración

        ### 4. Series
        - Sucesiones y sumas parciales
        - Series convergentes, divergentes y absolutamente convergentes
        - Series conocidas
        - Criterios de convergencia
        """)

    # PESTAÑA PREFACIO
    with pestanas[1]:
        st.subheader("Prefacio")

        with st.expander("1. Funciones reales de variable real"):
            st.write(
                r"Una función es una relación entre dos conjuntos representado por pares ordenados en el que "
                r"el primer valor de los pares no se repite."
            )
                
            st.write(
                r"Formalmente: sean $A,B$ conjuntos y la función $f:A\rightarrow B$ una función, o sea si el "
                r"par ordenado $(a,b)$ tiene la relación $f$, entonces $b=f(a)$, y si $(a,b)$ y $(a,c)$ están "
                r"en la misma relación $f$ entonces $b=c$."
            )
                
            st.write(
                r"Una función real de variable real $f:A\rightarrow B$, se da cuando $A$ y $B$ son subconjuntos "
                r"de $\mathbb{R}$, ejemplos:"
            )

            st.latex(r"f(x)=x^2+x+1")

            st.latex(r"g(x)=\sin(3x)")

            st.latex(r"h(x)=5e^{-3x}")

        with st.expander("2. Dominio y rango de una función"):
            st.write(
                r"Sea una función $f$, el #dominio o preimagen# de dicha función es el conjunto formado por las "
                r"primeras componentes de los pares ordenados que vienen de la función."
            )

            st.write(
                r"Ejemplo, si $f(x)=\sqrt{x}$ entonces el dominio de $f$ sería $[0,+\infty\rangle$ porque solo "
                r"se le puede sacar la raíz cuadrada a números no negativos."
            )

            st.write(
                r"El #rango o imagen# de una función es el conjunto formado por las segundas componentes de los "
                r"pares ordenados que vienen de la función."
            )

            st.write(
                r"Ejemplo, si $f(x)=x^2+1$ entonces el rango de $f$ sería $[1,+\infty\rangle$ porque el valor de "
                r"$x^2$ siempre es mayor o igual que $0$ y al sumarle $1$ obtenemos que $f(x)\geq 1~\forall "
                r"x\in\mathbb{R}$"
            )

        with st.expander("3. Puntos de acumulación"):
            st.write(
                r"Primero definamos lo que es una vecindad de un punto, sea $r>0$ una vecindad $B_r$ del punto "
                r"$x\in\mathbb{R}$ se define como:"
            )

            st.latex(
                r"B_r(x)=\{a\in\mathbb{R}: |x-a|<r\}"
            )

            st.write(
                r"Se tiene que $x_0$ es un punto de acumulación de un conjunto $A\subset\mathbb{R}$ si "
                r"para todo $r>0$ la vecindad $B_r(x_0)$ tiene elementos de $A$ distintos de $x_0$, o sea:"
            )

            st.latex(
                r"\forall r>0: (B_r(x_0)-\{x_0\})\cap A\neq\emptyset\}"
            )

            st.write(
                r"Por ejemplo, en el intervalo $A=\langle 1,3 \rangle$, $2$ es un punto de acumulación porque "
                r"para todo $r>0$ la vecindad $B_r(x_0)$ tiene elementos de $A$ distintos de $x_0$, o sea:"
            )

            st.latex(
                r"\forall r>0: (\langle 2-r,2+r \rangle-\{2\})\cap \langle 1,3 \rangle\neq\emptyset"
            )

            st.write(
                r"Pero en el conjunto $[3,4] \cup \{5\}$ el punto $5$ no es un punto de acumulación porque "
                r"sea $r=\frac{1}{2}$:"
            )

            st.latex(
                r"\left(\left< 5-\frac{1}{2},5+\frac{1}{2} \right>-\{5\}\right)\cap ([3,4] \cup \{5\})=\emptyset"
            )

    # PESTAÑA LÍMITES
    with pestanas[2]:
        st.subheader("Límites")

        with st.expander("1. Definición formal del límite"):
            st.write(
                "El límite describe el valor al que se aproxima una función cuando su variable se acerca "
                "a un punto de acumulación."
            )

            st.latex(r"\lim_{x\to a} f(x)=L")

            st.write(
                r"La definición formal de que el límite de $f(x)$ es $L$ cuando $x$ tiende al punto de acumulación "
                r"$a$ si para cada epsilon positivo existe un delta positivo tal que:"
            )

            st.latex(
                r"\forall \varepsilon>0,\ \exists \delta>0:\quad 0<|x-a|<\delta\Rightarrow |f(x)-L|<\varepsilon"
            )

            st.write(
                r"Esto quiere decir, que si $x$ está suficientemente cerca a $a$, entonces $f(x)$ "
                r"estará cerca o será igual a $L$. Por ejemplo:"
            )

            st.latex(r"\lim_{x\to 2} x^2=4")

            st.write(
                r"O sea, hay que demostrar que:"
            )

            st.latex(
                r"\forall \varepsilon>0,\ \exists \delta>0:"
                r"\quad 0<|x-2|<\delta"
                r"\Rightarrow |x^2-4|<\varepsilon"
            )

            st.write(
                r"Para esto, vamos a imponer que:"
            )

            st.latex(
                r"|x-2|<1"
            )

            st.write(
                r"Por desigualdad triangular:"
            )

            st.latex(
                r"|x+2|=|x-2+4|\leq|x-2|+4<1+4=5"
            )

            st.write(
                r"Tenemos que:"
            )

            st.latex(
                r"|x^2-4|=|x+2||x-2|<5|x-2|"
            )

            st.write(
                r"O sea, necesitamos que $5|x-2|<\varepsilon$, entonces $|x-2|<\frac{\varepsilon}{5}$, "
                r"por lo que nuestro $\delta$ lo podemos definir como:"
            )

            st.latex(
                r"\delta=\min\{1,\varepsilon/5\}>0"
            )

            st.write(
                r"Por lo que si $|x-2|<\delta$, entonces $|x-2|<1$ y por la desigualdad triangular "
                r"anterior $|x+2|<5$, multiplicando ambos:"
            )

            st.latex(
                r"|x^2-4|=|x+2||x-2|<5|x-2|<5\frac{\varepsilon}{5}=\varepsilon"
            )

            st.write(
                r"Y como $\varepsilon$ era arbitrario: "
            )

            st.latex(
                r"\forall \varepsilon>0,\ \exists \delta>0:"
                r"\quad 0<|x-2|<\delta"
                r"\Rightarrow |x^2-4|<\varepsilon"
            )

            st.write(
                "Por lo que queda demostrado el límite."
            )

            st.write(
                "Ahora vamos a demostrar lo contrario, que el límite no es igual al valor dado, por ejemplo:"
            )

            st.latex(
                r"\lim_{x\to 1}x^2\neq 2,"
            )

            st.write(
                "O sea que queremos demostrar que:"
            )

            st.latex(
                r"\exists \varepsilon_0>0,\ \forall \delta>0:\quad 0<|x-1|<\delta\Rightarrow |x^2-2|\geq\varepsilon_0"
            )

            st.write(
                r"Como sabemos que la verdadera respuesta es $1$, vamos a imponer que $\varepsilon_0=1/2$ "
                r"y vamos a demostrar que para cualquier $\delta>0$ se cumple la desigualdad. Sea:"
            )

            st.latex(
                r"x=1+\min\left\{\frac{\delta}{2},\frac{1}{10}\right\}\Rightarrow |x-1|=\min\left\{\frac{\delta}{2}"
                r",\frac{1}{10}\right\}<\delta,\quad x\neq 1"
            )

            st.write(
                r"Entonces:"
            )

            st.latex(
                r"x<1+\frac{1}{10}=\frac{11}{10}"
            )

            st.latex(
                r"x^2<\left(\frac{11}{10}\right)^2=\frac{121}{100}"
            )

            st.latex(
                r"x^2-2<\frac{121}{100}-2=-\frac{79}{100}<0"
            )

            st.latex(
                r"|x^2-2|>\frac{79}{100}>\frac{1}{2}=\varepsilon_0"
            )

            st.write(
                r"Por lo que queda demostrado que el límite no es igual a $2$."
            )

        with st.expander("2. Límites laterales"):
            st.write(
                "El límite por la izquierda estudia valores con x menor que a; el límite por la derecha "
                "estudia valores con x mayor que a."
            )

            st.latex(
                r"\lim_{x\to a^-}f(x),\qquad "
                r"\lim_{x\to a^+}f(x)"
            )

            st.write(
                "Si ambos límites laterales existen y son iguales, entonces el límite existe y es igual a ese valor. "
                "Un ejemplo de límites que no existen es el siguiente:"
            )

            st.latex(
                r"\lim_{x\to 0^-}\frac{1}{x}=-\infty,\qquad \lim_{x\to 0^+}\frac{1}{x}=\infty"
            )

            st.write(
                r"Como los límites laterales no son iguales, el límite $\lim_{x\to 0}\frac{1}{x}$ no existe."
            )

            st.write(
                r"**Discontinuidad removible:**"
            )

            st.write(
                r"Si $\lim_{x\to a^-}f(x)=\lim_{x\to a^+}f(x)$, pero $f(a)$ no está definido o es distinto al límite, "
                r"entonces la función tiene una discontinuidad removible en $a$."
            )

            st.write(
                r"Por ejemplo, la función $f(x)=\frac{x^2-1}{x-1}$ tiene una discontinuidad removible en $x=1$, porque:"
            )

            st.latex(
                r"\lim_{x\to 1^-}\frac{x^2-1}{x-1}=\lim_{x\to 1^+}\frac{x^2-1}{x-1}=2"
            )

            st.write(
                r"Pero $f(1)$ no está definido, por lo que la función tiene una discontinuidad removible en $x=1$."
            )

            st.write(
                r"**Discontinuidad de salto:**"
            )

            st.write(
                r"Si $\lim_{x\to a^-}f(x)\neq\lim_{x\to a^+}f(x)$, entonces la función tiene una discontinuidad de salto en $a$."
            )

            st.write(
                r"Por ejemplo, la función $f(x)=\begin{cases}1,&    x<0\\2,&x\geq 0\end{cases}$ tiene una discontinuidad de salto en $x=0$, porque:"
            )

            st.latex(
                r"\lim_{x\to 0^-}f(x)=1\neq\lim_{x\to 0^+}f(x)=2"
            )

        with st.expander("3. Límites al infinito"):
            st.write(
                "Existen 2 casos:" 
            )

            st.markdown(
                r"**1. Cuando $x$ tiende a un punto de acumulación y la función tiende a infinito:**"
            )

            st.latex(
                r"\lim_{x\to a}f(x)=+\infty,\qquad \lim_{x\to a}f(x)=-\infty"
            )

            st.write(
                r"Para el caso $+\infty$ quiere decir que:"
            )

            st.latex(
                r"\forall M>0,\ \exists \delta>0:\quad 0<|x-a|<\delta\Rightarrow f(x)>M"
            )

            st.write(
                r"Y para el caso $-\infty$:"
            )

            st.latex(
                r"\forall M>0,\ \exists \delta>0:\quad 0<|x-a|<\delta\Rightarrow f(x)<-M"
            )

            st.write(
                r"Por ejemplo, demostraremos que $\lim_{x\to 0}\frac{1}{x^2}=+\infty$:"
            )

            st.latex(
                r"\forall M>0,\ \exists \delta>0:\quad 0<|x-0|<\delta\Rightarrow \frac{1}{x^2}>M"
            )

            st.write(
                "Impongamos:"
            )

            st.latex(
                r"0<|x|<1\Rightarrow 0<|x|^2<1\Rightarrow \frac{1}{x^2}>1"
            )

            st.write(
                "Asignando:"
            )

            st.latex(
                r"\delta=\min\left\{1, \frac{1}{\sqrt{M}}\right\}"
            )

            st.write(
                r"Por lo que si $0<|x|<\delta$, entonces $0<|x|<1$, y se cumple que:"
            )

            st.latex(
                r"\frac{1}{x^2}>\frac{1}{\delta^2}\geq "
                r"\frac{1}{\left(\min\left\{1, \frac{1}{\sqrt{M}}\right\}\right)^2}"
                r"=\max\{1, M\}\geq M"
            )

            st.write(
                r"**2. Cuando $x$ tiende a infinito y la función tiende a un valor finito:**"
            )

            st.latex(
                r"\lim_{x\to \infty}f(x)=L,\qquad \lim_{x\to -\infty}f(x)=L"
            )

            st.write(
                r"Para el caso $+\infty$ quiere decir que:"
            )

            st.latex(
                r"\forall \varepsilon>0,\ \exists M>0:\quad x>M\Rightarrow |f(x)-L|<\varepsilon"
            )

            st.write(
                r"Para el caso $-\infty$ quiere decir que:"
            )

            st.latex(
                r"\forall \varepsilon>0,\ \exists M>0:\quad x<-M\Rightarrow |f(x)-L|<\varepsilon"
            )

            st.write(
                r"Por ejemplo, demostraremos que $\lim_{x\to \infty}\frac{1}{x}=0$:"
            )

            st.write(
                "Impongamos:"
            )

            st.latex(
                r"x>1 \Rightarrow 0<\frac{1}{x}<1"
            )

            st.write(
                "Asignando:"
            )

            st.latex(
                r"M=\max\left\{1, \frac{1}{\varepsilon}\right\}"
            )

            st.write(
                r"Por lo que si $x>M$, entonces $x>1$, y se cumple que:"
            )

            st.latex(
                r"\left|\frac{1}{x}-0\right|=\frac{1}{x}<\frac{1}{\max\left\{1, \frac{1}{\varepsilon}\right\}}"
                r"=\min\{1, \varepsilon\}\leq \varepsilon"
            )

            st.write(
                r"**3. Cuando $x$ tiende a infinito y la función tiende a infinito:**"
            )

            st.latex(
                r"\lim_{x\to \infty}f(x)=+\infty,\qquad \lim_{x\to -\infty}f(x)=-\infty,"
                r"\qquad \lim_{x\to \infty}f(x)=-\infty,\qquad \lim_{x\to -\infty}f(x)=+\infty"
            )

            st.write(
                r"Este último es una combinación de los dos casos anteriores, y se puede demostrar de manera similar."
            )

        with st.expander("4. Propiedades de los límites"):
            st.write(
                r"Si $f$ es contínua en $a$, entonces:"
            )

            st.latex(
                r"\lim_{x\to a}f(x)=f(a)"
            )

            st.write(
                r"Si $\lim_{x\to a}f(x)=L$ y $\lim_{x\to a}g(x)=M$, entonces:"
            )

            st.latex(
                r"\lim_{x\to a}(f(x)+g(x))=L+M"
            )

            st.latex(
                r"\lim_{x\to a}(f(x)-g(x))=L-M"
            )

            st.latex(
                r"\lim_{x\to a}(f(x)\cdot g(x))=L\cdot M"
            )

            st.latex(
                r"\lim_{x\to a}\left(\frac{f(x)}{g(x)}\right)=\frac{L}{M},\quad M\neq 0"
            )

            st.latex(
                r"\lim_{x\to a}(c\cdot f(x))=c\cdot L,\quad c\in \mathbb{R}"
            )

            st.write(
                r"Si $\lim_{x\to a}f(x)=L$ y $\lim_{x\to a}g(x)=\pm\infty$, entonces:"
            )

            st.latex(
                r"\lim_{x\to a}(f(x)+g(x))=\pm\infty"
            )

            st.latex(
                r"\lim_{x\to a}(f(x)\cdot g(x))=\pm\infty"
            )

            st.latex(
                r"\lim_{x\to a}\left(\frac{f(x)}{g(x)}\right)=0"
            )

        with st.expander("5. Límites notables"):
            st.latex(
                r"\lim_{x\to 0}\frac{\sin(x)}{x}=1"
            )

            # with st.expander("Demostración:"):
            #     st.write(
            #         "Si graficamos el círculo de radio 1:"
            #     )

            #     # Crear dos columnas: deslizador a la izquierda y gráfica a la derecha
            #     col_control, col_grafica = st.columns([1, 4])

            #     # Ángulo en grados
            #     with col_control:
            #         angulo_grados = st.slider(
            #             "Ángulo x (grados)",
            #             min_value=-70,
            #             max_value=70,
            #             value=45,
            #             step=1,
            #             key="angulo_circulo"
            #         )

            #     # Convertir a radianes
            #     angulo = np.radians(angulo_grados)

            #     # Coordenadas del punto sobre el círculo
            #     coseno = np.cos(angulo)
            #     seno = np.sin(angulo)
            #     tangente = np.tan(angulo)

            #     # Crear figura
            #     fig = plt.figure(figsize=(4, 4), dpi=100)
            #     ax = fig.add_axes([0.12, 0.12, 0.76, 0.76])

            #     # Círculo unitario
            #     theta = np.linspace(0, 2*np.pi, 400)

            #     ax.plot(
            #         np.cos(theta),
            #         np.sin(theta),
            #         color="blue",
            #         linewidth=2
            #     )

            #     # Ejes coordenados
            #     ax.axhline(0, color="black", linewidth=1)
            #     ax.axvline(0, color="black", linewidth=1)

            #     # Radio que forma el ángulo
            #     ax.plot(
            #         [0, coseno],
            #         [0, seno],
            #         color="blue",
            #         linewidth=2,
            #         label="Radio"
            #     )

            #     # Arco correspondiente al ángulo
            #     theta_arco = np.linspace(0, angulo, 100)

            #     ax.plot(
            #         0.25*np.cos(theta_arco),
            #         0.25*np.sin(theta_arco),
            #         color="purple",
            #         linewidth=2
            #     )

            #     # Etiqueta del ángulo
            #     ax.text(
            #         0.32*np.cos(angulo/2),
            #         0.32*np.sin(angulo/2),
            #         "x",
            #         color="purple",
            #         fontsize=14
            #     )

            #     # Segmento que representa el seno
            #     ax.plot(
            #         [coseno, coseno],
            #         [0, seno],
            #         color="green",
            #         linewidth=3,
            #         label="sen(x)"
            #     )

            #     # Recta tangente al círculo en (1,0)
            #     ax.axvline(
            #         1,
            #         color="gray",
            #         linestyle="--",
            #         linewidth=1.5,
            #         label="Recta tangente"
            #     )

            #     # Segmento que representa la tangente
            #     ax.plot(
            #         [1, 1],
            #         [0, tangente],
            #         color="red",
            #         linewidth=3,
            #         label="tan(x)"
            #     )

            #     # Recta que une el origen con el punto de la tangente
            #     ax.plot(
            #         [0, 1],
            #         [0, tangente],
            #         color="red",
            #         linestyle=":",
            #         alpha=0.6
            #     )

            #     # Etiquetas
            #     ax.text(coseno + 0.05, seno, r"$(\cos x,\sin x)$", fontsize=5)
            #     ax.text(coseno + 0.05, seno/2, r"$\sin(x)$", color="green", fontsize=6)
            #     ax.text(1.05, tangente/2, r"$\tan(x)$", color="red", fontsize=6)
            #     ax.text(-0.12, -0.12, "O", fontsize=11)
            #     ax.text(1.02, -0.12, "1", fontsize=11)

            #     # Configuración de los ejes
            #     ax.set_xlim(-1.4, 1.7)
            #     ax.set_ylim(-2.9, 2.9)
            #     ax.set_aspect("equal")
            #     ax.set_xlabel("x")
            #     ax.set_ylabel("y")
            #     ax.grid(alpha=0.3)
            #     ax.legend(fontsize=6, loc="upper left")

            #     ax.set_xlim(-1.7, 1.7)
            #     ax.set_ylim(-2.9, 2.9)

            #     ax.set_aspect("equal", adjustable="box")
            #     ax.set_autoscale_on(False)

            #     ax.set_xlabel("x")
            #     ax.set_ylabel("y")
            #     ax.grid(alpha=0.3)
            #     ax.legend(fontsize=6, loc="upper left")

            #     # Mostrar gráfica en la columna derecha
            #     with col_grafica:
            #         st.pyplot(fig, use_container_width=False, clear_figure=False)

            #     plt.close(fig)

            #     # Valores numéricos
            #     col1, col2, col3 = st.columns(3)

            #     col1.metric("sen(x)", f"{seno:.4f}")
            #     col2.metric("cos(x)", f"{coseno:.4f}")
            #     col3.metric("tan(x)", f"{tangente:.4f}")


            st.latex(
                r"\lim_{x\to 0}\frac{1 - \cos(x)}{x}=0"
            )

            st.latex(
                r"\lim_{x\to 0}\frac{1 - \cos(x)}{x^2}=\frac{1}{2}"
            )

            st.latex(
                r"\lim_{x\to \infty}\left(1+\frac{1}{x}\right)^x=e"
            )

            st.latex(
                r"\lim_{x\to 0}\frac{e^x-1}{x}=1"
            )

            st.latex(
                r"\lim_{x\to 0}\frac{\ln(1+x)}{x}=1"
            )

        with st.expander("6. Indeterminaciones"):

            st.write(
                r"Una indeterminación es una expresión que no tiene un valor único determinado. Existen 7 tipos de indeterminaciones:"
            )

            st.write(
                r"**1. $\frac{0}{0}$**"
            )

            st.write(
                r"Para poder resolver esta indeterminación, se pueden utilizar técnicas como la factorización ya que muchas veces el numerador y"
                r"el denominador tienen factores comunes que se pueden cancelar."
            )

            st.write(
                "Ejemplo:"
            )

            st.latex(
                r"\lim_{x\to 1}\frac{x^2-1}{x-1}=\frac{0}{0}"
            )

            st.write(
                r"Factorizando el numerador:"
            )

            st.latex(
                r"\lim_{x\to 1}\frac{(x-1)(x+1)}{x-1}=\lim_{x\to 1}(x+1)=2"
            )

            st.write(
                r"**2. $\frac{\infty}{\infty}$**"
            )

            st.write(
                r"Para poder resolver esta indeterminación, se puede convertir a una indeterminación del tipo $\frac{0}{0}$, por ejemplo, si "
                r"tenemos $\frac{\infty}{\infty}$, podemos dividir el numerador y el denominador por la misma cantidad que tiende a infinito."
            )

            st.write(
                "Ejemplo:"
            )

            st.latex(
                r"\lim_{x\to \infty}\frac{3x^2+2x}{5x^2+7}=\frac{\infty}{\infty}"
            )

            st.write(
                r"Dividiendo el numerador y el denominador por $x^2$:"
            )

            st.latex(
                r"\lim_{x\to \infty}\frac{3+\frac{2}{x}}{5+\frac{7}{x^2}}=\frac{3+0}{5+0}=\frac{3}{5}"
            )

            st.write(
                r"**3. $0\cdot \infty$**"
            )

            st.write(
                r"Para poder resolver esta indeterminación, se puede convertir a una indeterminación del tipo $\frac{0}{0}$, por ejemplo, si "
                r"tenemos $0\cdot \infty$, podemos escribirlo como $\frac{0}{\frac{1}{\infty}}$ o $\frac{\infty}{\frac{1}{0}}$, y así obtener "
                r"una indeterminación del tipo $\frac{0}{0}$ o $\frac{\infty}{\infty}$."
            )

            st.write(
                r"**4. $\infty - \infty$**"
            )

            st.write(
                r"Para poder resolver esta indeterminación, se puede convertir a una indeterminación del tipo $\frac{\infty}{\infty}$, por ejemplo, "
                r"si tenemos $\infty - \infty$, lo multiplicamos y dividimos por su conjugado, o sea, si tenemos $\infty - \infty$, podemos escribirlo "
                r"como $\frac{\infty^2 - \infty^2}{\infty + \infty}$ y en este caso, uno de los términos supera al otro."
            )

            st.write(
                "Ejemplo:"
            )

            st.latex(
                r"\lim_{x\to \infty}\left(\sqrt{x^2+1}-\sqrt{x^2-1}\right)=\infty-\infty"
            )

            st.write(
                r"Multiplicando y dividiendo por el conjugado:"
            )

            st.latex(
                r"\lim_{x\to \infty}\frac{(\sqrt{x^2+1}-\sqrt{x^2-1})(\sqrt{x^2+1}+\sqrt{x^2-1})}{\sqrt{x^2+1}+\sqrt{x^2-1}}"
            )

            st.latex(
                r"\lim_{x\to \infty}\frac{(x^2+1)-(x^2-1)}{\sqrt{x^2+1}+\sqrt{x^2-1}}=\lim_{x\to \infty}\frac{2}{\sqrt{x^2+1}+\sqrt{x^2-1}}=0"
            )

            st.write(
                r"**Para el resto de casos, necesitamos usar un método del cual se hablará en la sección de derivadas, llamado regla de L'Hôpital, "
                r"que nos permite resolver indeterminaciones del tipo $\frac{0}{0}$ y $\frac{\infty}{\infty}$.**"
            )

            st.write(
                r"**5. $0^0$**"
            )

            st.write(
                r"Para resolver esta indeterminación, se usa el logaritmo natural, ya que $0^0=e^{\ln(0^0)}=e^{0\cdot (-\infty)}$, y así se convierte en "
                r"una indeterminación del tipo $0\cdot \infty$."
            )

            st.write(
                r"**6. $\infty^0$**"
            )

            st.write(
                r"Para resolver esta indeterminación, se usa el logaritmo natural, ya que $\infty^0=e^{\ln(\infty^0)}=e^{0\cdot \infty}$, y así se "
                r"convierte enuna indeterminación del tipo $0\cdot \infty$."
            )

            st.write(
                r"**7. $1^\infty$**"
            )

            st.write(
                r"Para resolver esta indeterminación, recordemos que $\lim_{x\to \infty}\left(1+\frac{a}{x}\right)^{bx}=e^{ab}$ por lo que podemos "
                r"reescribir la expresión a un caso similar."
            )

    # PESTAÑA DERIVADAS
    with pestanas[3]:
        st.subheader("Derivadas")

        with st.expander("1. Definición de derivada"):
            st.write(
                r"La derivada de una función $f$ en un punto $a$ es el límite del cociente incremental cuando el incremento tiende a cero:"
            )

            st.latex(
                r"f'(a)=\lim_{h\to 0}\frac{f(a+h)-f(a)}{h}"
            )

            st.write(
                r"Si este límite existe, decimos que la función es derivable en $a$."
            )

            st.write(
                r"Otra forma de escribir la derivada es:"
            )

            st.latex(
                r"f'(a)=\lim_{x\to a}\frac{f(x)-f(a)}{x-a}"
            )

            st.write(
                r"Si la función es derivable en todos los puntos de su dominio, decimos que la función es derivable."
            )
            st.write(
                r"Si $f$ es derivable por la izquierda y por la derecha en $a$, entonces:"
            )

            st.latex(
                r"f'(a^-)=\lim_{h\to 0^-}\frac{f(a+h)-f(a)}{h},\qquad "
                r"f'(a^+)=\lim_{h\to 0^+}\frac{f(a+h)-f(a)}{h}"
            )

            st.write(
                r"Si ambos límites laterales existen y son iguales, entonces la función es derivable en $a$ y se cumple que:"
            )

            st.latex(
                r"f'(a)=f'(a^-)=f'(a^+)"
            )

            st.write(
                r"Si los límites laterales no son iguales, entonces la función no es derivable en $a$."
            )

            st.write(
                r"Por ejemplo, la función $f(x)=|x|$ no es derivable en $x=0$, porque:"
            )

            st.latex(
                r"f'(0^-)=\lim_{h\to 0^-}\frac{|0+h|-|0|}{h}=\lim_{h\to 0^-}\frac{-h}{h}=-1"
            )

            st.latex(
                r"f'(0^+)=\lim_{h\to 0^+}\frac{|0+h|-|0|}{h}=\lim_{h\to 0^+}\frac{h}{h}=1"
            )

        with st.expander("2. Interpretación geométrica"):
            st.write(
                r"La derivada de una función en un punto nos da la pendiente de una recta especial que corta a la curva de la función en ese punto "
                r"llamada recta tangente."
            )

            # Función y parámetros
            def f(x):
                return x**2

            a = 1
            h = 1

            # Pendientes
            m_secante = (f(a + h) - f(a)) / h
            m_tangente = 2 * a

            # Rectas
            def secante(x):
                return f(a) + m_secante * (x - a)

            def tangente(x):
                return f(a) + m_tangente * (x - a)

            x = np.linspace(-0.5, 3, 300)

            col1, col2 = st.columns(2)

            # GRÁFICA 1: SECANTE
            with col1:
                fig1, ax1 = plt.subplots(figsize=(4, 3))

                ax1.plot(x, f(x), label="f(x) = x²")
                ax1.plot(x, secante(x), "--", label="Recta secante")

                ax1.scatter([a, a+h], [f(a), f(a+h)], color="red", zorder=3)

                ax1.annotate("P", (a, f(a)), xytext=(5, -15),
                            textcoords="offset points")
                ax1.annotate("Q", (a+h, f(a+h)), xytext=(5, 5),
                            textcoords="offset points")

                ax1.set_title("Recta secante")
                ax1.set_xlabel("x")
                ax1.set_ylabel("y")
                ax1.grid(True, alpha=0.3)
                ax1.legend()

                st.pyplot(fig1, use_container_width=False)
                plt.close(fig1)

            # GRÁFICA 2: TANGENTE
            with col2:
                fig2, ax2 = plt.subplots(figsize=(4, 3))

                ax2.plot(x, f(x), label="f(x) = x²")
                ax2.plot(x, tangente(x), "--", color="green",
                        label="Recta tangente")

                ax2.scatter(a, f(a), color="red", zorder=3)
                ax2.annotate("P", (a, f(a)), xytext=(5, -15),
                            textcoords="offset points")

                ax2.set_title("Recta tangente")
                ax2.set_xlabel("x")
                ax2.set_ylabel("y")
                ax2.grid(True, alpha=0.3)
                ax2.legend()

                st.pyplot(fig2, use_container_width=False)
                plt.close(fig2)

            st.write(
                r"Si $f'(a)>0$, la función es creciente en $a$; si $f'(a)<0$, la función es decreciente en $a$; y si $f'(a)=0$, el punto puede ser un " 
                r"máximo, mínimo o punto de inflexión."
            )

            funciones = [
                {
                    "nombre": "Mínimo local",
                    "formula": r"f(x)=x^2",
                    "derivada": r"f'(x)=2x",
                    "f": lambda x: x**2,
                    "df": lambda x: 2*x,
                    "descripcion": "La función pasa de decreciente a creciente."
                },
                {
                    "nombre": "Máximo local",
                    "formula": r"f(x)=-x^2",
                    "derivada": r"f'(x)=-2x",
                    "f": lambda x: -x**2,
                    "df": lambda x: -2*x,
                    "descripcion": "La función pasa de creciente a decreciente."
                },
                {
                    "nombre": "Punto de inflexión estacionario",
                    "formula": r"f(x)=x^3",
                    "derivada": r"f'(x)=3x^2",
                    "f": lambda x: x**3,
                    "df": lambda x: 3*x**2,
                    "descripcion": "La función cambia de concavidad, pero sigue siendo creciente."
                }
            ]

            x = np.linspace(-2, 2, 400)

            for datos in funciones:

                st.markdown(f"### {datos['nombre']}")
                st.latex(datos["formula"])
                st.latex(datos["derivada"])

                fig, ax = plt.subplots(figsize=(8, 4))

                ax.plot(x, datos["f"](x), label="Función original")
                ax.axhline(0, color="black", linewidth=0.8)
                ax.axvline(0, color="gray", linestyle="--", alpha=0.7)

                ax.scatter(
                    [0], [datos["f"](0)],
                    color="red",
                    zorder=3,
                    label="Punto donde f'(x) = 0"
                )

                ax.set_xlabel("x")
                ax.set_ylabel("f(x)")
                ax.grid(True, alpha=0.3)
                ax.legend()

                st.pyplot(fig, use_container_width=False)
                plt.close(fig)

                st.write(datos["descripcion"])

        with st.expander("3. Reglas de derivación"):
            st.write(
                r"Si $f$ y $g$ son funciones derivables, entonces:"
            )

            st.latex(
                r"(f+g)'=f'+g'"
            )

            st.latex(
                r"(f-g)'=f'-g'"
            )

            st.latex(
                r"(f\cdot g)'=f'\cdot g+f\cdot g'"
            )

            with st.expander("Demostración"):
                pass

            st.latex(
                r"\left(\frac{f}{g}\right)'=\frac{f'\cdot g-f\cdot g'}{g^2},\quad g\neq 0"
            )

            st.latex(
                r"(c\cdot f)'=c\cdot f',\quad c\in \mathbb{R}"
            )

            st.write(
                r"Si $f$ es derivable y $g$ es derivable, entonces la composición $f\circ g$ es derivable y se cumple la regla de la cadena:"
            )

            st.latex(
                r"(f\circ g)'(x)=f'(g(x))\cdot g'(x)"
            )

            st.write(
                r"Si $f$ es derivable e invertible, entonces:"
            )

            st.latex(
                r"(f^{-1}(x))'=\frac{1}{f'(f^{-1}(x))},\quad f'(f^{-1}(x))\neq 0"
            )

        with st.expander("4. Derivadas de funciones elementales"):

            st.latex(
                r"(x^n)'=nx^{n-1},\quad n\in \mathbb{R}"
            )

            st.latex(
                r"(\sin(x))'=\cos(x)"
            )

            st.latex(
                r"(\cos(x))'=-\sin(x)"
            )

            st.write(
                r"Estas 2 últimas derivadas se pueden demostrar usando la definición de derivada y los límites notables: "
                r"$\lim_{h \to 0} \frac{\sin h}{h} = 1$ y $\lim_{h \to 0} \frac{\cos h - 1}{h} = 0$"
            )

            st.latex(
                r"(\tan(x))'=\sec^2(x)"
            )

            st.latex(
                r"(\cot(x))'=-\csc^2(x)"
            )

            st.latex(
                r"(\sec(x))'=\sec(x)\tan(x)"
            )

            st.latex(
                r"(\csc(x))'=-\csc(x)\cot(x)"
            )

            st.write(
                r"Estas 4 últimas derivadas se pueden demostrar usando la definición de derivada y las identidades trigonométricas: "
                r"$\tan(x) = \frac{\sin(x)}{\cos(x)}$, $\cot(x) = \frac{\cos(x)}{\sin(x)}$, $\sec(x) = \frac{1}{\cos(x)}$ y $\csc(x) = \frac{1}{\sin(x)}$"
            )

            st.latex(
                r"(e^x)'=e^x"
            )

            st.latex(
                r"(a^x)'=a^x\ln(a),\quad a>0"
            )

            st.latex(
                r"(\ln(x))'=\frac{1}{x},\quad x>0"
            )

            st.latex(
                r"(\log_a(x))'=\frac{1}{x\ln(a)},\quad x>0,\ a>0,\ a\neq 1"
            )

            st.write(
                r"Estas 2 últimas derivadas se pueden demostrar usando la definición de derivada y las propiedades de los logaritmos: "
                r"$\ln(x) = \log_e(x)$ y $\log_a(x) = \frac{\ln(x)}{\ln(a)}$ y el límite notable: $\lim_{h \to 0} \frac{a^h - 1}{h} = \ln(a)$"
            )

        with st.expander("5. Relación entre derivadas y continuidad"):
            st.write(
                r"Si una función es derivable en un punto, entonces es continua en ese punto. "
                r"Sin embargo, la recíproca no es necesariamente cierta: una función puede ser continua en un punto pero no ser derivable allí."
            )

            st.write(
                r"Por ejemplo, la función $f(x) = |x|$ es continua en $x=0$, pero no es derivable allí, ya que los límites laterales de la derivada "
                r"no coinciden."
            )

            st.write(
                r"En resumen, la derivabilidad implica continuidad, pero la continuidad no implica derivabilidad."
            )

            st.write(
                "**Demostración:**"
            )

            st.write(
                r"Si $f$ es derivable en $a$, entonces:"
            )

            st.latex(
                r"\lim_{h\to 0}\frac{f(a+h)-f(a)}{h}=f'(a)"
            )

            st.write(
                r"Multiplicando ambos lados por $h$:"
            )

            st.latex(
                r"\lim_{h\to 0}(f(a+h)-f(a))=f'(a)\cdot \lim_{h\to 0}h=f'(a)\cdot 0=0"
            )

            st.write(
                r"Por lo que:"
            )

            st.latex(
                r"\lim_{h\to 0}f(a+h)=f(a)"
            )

            st.write(
                r"Y por la definición de límite, esto significa que $f$ es continua en $a$."
            )

        with st.expander("6. Regla de L'Hôpital"):
            st.write(
                r"La regla de L'Hôpital nos permite resolver límites que presentan indeterminaciones del tipo $\frac{0}{0}$ o $\frac{\infty}{\infty}$."
            )

            st.write(
                r"Si $\lim_{x\to a}f(x)=0$ y $\lim_{x\to a}g(x)=0$, o si $\lim_{x\to a}f(x)=\pm\infty$ y $\lim_{x\to a}g(x)=\pm\infty$, "
                r"entonces:"
            )

            st.latex(
                r"\lim_{x\to a}\frac{f(x)}{g(x)}=\lim_{x\to a}\frac{f'(x)}{g'(x)},"
                r"\quad \text{si el límite del lado derecho existe o es } \pm\infty"
            )

            st.write(
                r"La demostración es bastante compleja, por lo que solo vamos a demostrar un caso específico:"
            )

            st.write(
                r"Si $f$ y $g$ son derivables en $a$ y $f(a)=g(a)=0$, entonces:"
            )

            st.latex(
                r"\lim_{x\to a}\frac{f(x)}{g(x)}=\lim_{x\to a}\frac{f(x)-0}{g(x)-0}=\lim_{x\to a}\frac{f(x)-f(a)}{g(x)-g(a)}"
            )

            st.latex(
                r"=\frac{\lim_{x\to a}\frac{f(x)-f(a)}{x-a}}{\lim_{x\to a}\frac{g(x)-g(a)}{x-a}}=\frac{f'(a)}{g'(a)}"
            )
            
            st.write(
                "Ejemplos:"
            )
            
            st.write(
                "1)"
            )

            st.latex(
                r"\lim_{x\to 1}\frac{\ln(x)}{x-1}=\frac{0}{0} \text{ (indeterminación)}"
            )

            st.latex(
                r"\lim_{x\to 1}\frac{\ln(x)}{x-1}=\lim_{x\to 1}\frac{(\ln(x))'}{(x-1)'}=\lim_{x\to 1}\frac{1/x}{1}=\lim_{x\to 1}\frac{1}{x}=1"
            )
            
            st.write(
                "2)"
            )

            st.latex(
                r"\lim_{x\to 0} x\ln(x) = \lim_{x\to 0} \frac{\ln(x)}{1/x} = \frac{-\infty}{\infty} \text{ (indeterminación)}"
            )

            st.latex(
                r"\lim_{x\to 0} \frac{\ln(x)}{1/x} = \lim_{x\to 0} \frac{(\ln(x))'}{\left(1/x\right)'} = \lim_{x\to 0} \frac{1/x}{-1/x^2} = \lim_{x\to 0} -x = 0"
            )

            st.write(
                "**Pero cuidado, la regla no siempre funciona, por ejemplo:**"
            )

            st.write(
                "1)"
            )

            st.latex(
                r"\lim_{x\to\infty} \frac{x+\sin(x)}{x} = \frac{\infty}{\infty} \text{ (indeterminación)}"
            )

            st.latex(
                r"\lim_{x\to\infty} \frac{x+\sin(x)}{x} = \lim_{x\to\infty} \frac{(x+\sin(x))'}{(x)'} = \lim_{x\to\infty} \frac{1+\cos(x)}{1}"
            )

            st.write(
                r"Pero $\lim_{x\to\infty} 1+\cos(x)$ no existe, ya que $\cos(x)$ oscila entre -1 y 1, por lo que la regla de L'Hôpital no nos ayuda a "
                r"resolver este límite."
            )

            st.write(
                r"Este límite se debe resolver de forma algebráica, dividiendo el numerador y el denominador por $x$:"
            )

            st.latex(
                r"\lim_{x\to\infty} \frac{x+\sin(x)}{x} = \lim_{x\to\infty} \frac{1+\frac{\sin(x)}{x}}{1} = 1"
            )

            st.write(
                "2)"
            )

            st.latex(
                r"\lim_{x\to \infty} \frac{\sqrt{x^2+1}}{x} = \frac{\infty}{\infty} \text{ (indeterminación)}"
            )

            st.latex(
                r"\lim_{x\to \infty} \frac{\sqrt{x^2+1}}{x} = \lim_{x\to \infty} \frac{(\sqrt{x^2+1})'}{(x)'} = \lim_{x\to \infty} \frac{x/\sqrt{x^2+1}}{1}"
                r"= \lim_{x\to \infty} \frac{x}{\sqrt{x^2+1}} = \frac{\infty}{\infty} \text{ (indeterminación)}"
            )

            st.write(
                r"Esto normalmente no es problema, podemos usar de nuevo la regla de L'Hôpital:"
            )

            st.latex(
                r"\lim_{x\to \infty} \frac{x}{\sqrt{x^2+1}} = \lim_{x\to \infty} \frac{(x)'}{(\sqrt{x^2+1})'} = \lim_{x\to \infty} \frac{1}{x/\sqrt{x^2+1}}"
                r"= \lim_{x\to \infty} \frac{\sqrt{x^2+1}}{x}"
            )

            st.write(
                r"Como pueden ver, hemos vuelto al límite original, por lo que la regla de L'Hôpital no nos ayuda a resolver este límite. Para resolverlo, "
                r"debemos usar un método algebráico, dividiendo el numerador y el denominador por $x$:"
            )

            st.latex(
                r"\lim_{x\to \infty} \frac{\sqrt{x^2+1}}{x} = \lim_{x\to \infty} \frac{\frac{1}{x}\sqrt{x^2+1}}{\frac{1}{x}x} = \lim_{x\to \infty} \frac{\sqrt{1+\frac{1}{x^2}}}{1} = 1"
            )

    # PESTAÑA INTEGRALES
    with pestanas[4]:
        st.subheader("Integrales")

        with st.expander("1. Suma de Riemann"):
            st.write(
                r"Así como la derivada es el cambio en un intervalo arbitriamente pequeño, la integral es la suma de los cambios en intervalos arbitrariamente pequeños. "
                r"La integral de una función $f$ en un intervalo $[a,b]$ se denota como:"
            )

            st.latex(
                r"\int_a^b f(x)dx"
            )

            st.write(
                r"Y se define como el límite de una suma de Riemann:"
            )

            st.latex(
                r"\int_a^b f(x)dx = \lim_{n\to \infty} \sum_{i=1}^n f(x_i)\Delta x"
            )

            st.write(
                r"Donde $\Delta x = \frac{b-a}{n}$ y $x_i = a + i\Delta x$."
            )

            st.write(
                r"En una función real de variable real, la integral representa el área bajo la curva de la función entre los puntos $a$ y $b$. "
            )

            st.latex(r"f(x)=x^2,\qquad x\in[0,2]")

            # Definimos la función
            def f(x):
                return x**2

            # Intervalo de integración
            a = 0
            b = 2

            # Puntos para dibujar la curva
            x = np.linspace(a, b, 400)

            # Cantidad de rectángulos para cada aproximación
            n1 = 4
            n2 = 30

            # Crear las tres gráficas
            fig, axes = plt.subplots(1, 3, figsize=(16, 5))

            # GRÁFICA 1: APROXIMACIÓN CON POCOS RECTÁNGULOS

            dx1 = (b - a) / n1

            puntos1 = np.linspace(a, b - dx1, n1)
            alturas1 = f(puntos1)

            suma1 = np.sum(alturas1) * dx1

            axes[0].plot(x, f(x), color="blue", label="f(x) = x²")

            axes[0].bar(
                puntos1,
                alturas1,
                width=dx1,
                align="edge",
                alpha=0.3,
                edgecolor="black",
                label="Rectángulos"
            )

            axes[0].set_title(f"Poca precisión (n = {n1})")
            axes[0].set_xlabel("x")
            axes[0].set_ylabel("f(x)")
            axes[0].grid(alpha=0.3)
            axes[0].legend()

            # GRÁFICA 2: APROXIMACIÓN CON MUCHOS RECTÁNGULOS

            dx2 = (b - a) / n2

            puntos2 = np.linspace(a, b - dx2, n2)
            alturas2 = f(puntos2)

            suma2 = np.sum(alturas2) * dx2

            axes[1].plot(x, f(x), color="blue", label="f(x) = x²")

            axes[1].bar(
                puntos2,
                alturas2,
                width=dx2,
                align="edge",
                alpha=0.3,
                edgecolor="black",
                label="Rectángulos"
            )

            axes[1].set_title(f"Mayor precisión (n = {n2})")
            axes[1].set_xlabel("x")
            axes[1].grid(alpha=0.3)
            axes[1].legend()

            # GRÁFICA 3: INTEGRAL EXACTA

            area_exacta = 8 / 3

            axes[2].plot(x, f(x), color="blue", label="f(x) = x²")

            axes[2].fill_between(
                x,
                f(x),
                0,
                alpha=0.3,
                color="skyblue",
                label="Área bajo la curva"
            )

            axes[2].set_title("Integral definida")
            axes[2].set_xlabel("x")
            axes[2].grid(alpha=0.3)
            axes[2].legend()

            # AJUSTES FINALES

            for ax in axes:
                ax.set_xlim(a, b)
                ax.set_ylim(0, 4.5)

            fig.tight_layout()
            st.pyplot(fig, use_container_width=False)
            plt.close(fig)

            # COMPARACIÓN DE RESULTADOS

            col1, col2, col3 = st.columns(3)

            col1.metric("4 rectángulos", f"{suma1:.6f}")
            col2.metric("30 rectángulos", f"{suma2:.6f}")
            col3.metric("Área exacta", f"{area_exacta:.6f}")

            st.latex(r"\int_0^2 x^2\,dx=\frac{8}{3}")

        with st.expander("2. La integral es la inversa de la derivada"):

            st.write(
                r"Intuitivamente, si tenemos una función $f:[a,b] \to \mathbb{R}$, y definimos una nueva función $F:[a,b] \to \mathbb{R}$ como, "
                r"el área bajo la curva de $f$ desde $a$ hasta $x$, entonces el área desde un punto $x$ hasta un punto cercano $x+h$, será:"
            )

            st.latex(
                r"F(x+h)-F(x)=\int_x^{x+h}f(t)dt"
            )

            st.write(
                "Visualmente:"
            )

            st.latex(r"f(t)=t^2+1")

            # Función
            def f(t):
                return t**2 + 1

            # Intervalo
            x0 = 1
            h = 1
            x1 = x0 + h

            # Puntos para dibujar la función
            t = np.linspace(0, 3, 400)
            y = f(t)

            # Altura del rectángulo: máximo de la función en [x, x+h]
            altura = f(x1)

            # Crear gráfica
            fig, ax = plt.subplots(figsize=(9, 5))

            # Función
            ax.plot(t, y, color="blue", linewidth=2, label="f(t) = t² + 1")

            # Área bajo la curva
            t_area = np.linspace(x0, x1, 200)

            ax.fill_between(
                t_area,
                f(t_area),
                0,
                color="skyblue",
                alpha=0.6,
                label="Área bajo la curva"
            )

            # Rectángulo que contiene el área
            ax.bar(
                x0,
                altura,
                width=h,
                align="edge",
                color="orange",
                alpha=0.2,
                edgecolor="darkorange",
                linewidth=2,
                label="Rectángulo contenedor"
            )

            # Límites del intervalo
            ax.axvline(x0, color="black", linestyle="--", alpha=0.7)
            ax.axvline(x1, color="black", linestyle="--", alpha=0.7)

            # Etiquetas
            ax.text(
                x0, -0.12, "x",
                ha="center",
                va="top",
                fontsize=12,
                transform=ax.get_xaxis_transform()
            )

            ax.text(
                x1, -0.12, "x+h",
                ha="center",
                va="top",
                fontsize=12,
                transform=ax.get_xaxis_transform()
            )

            # Ajustes
            ax.set_xlim(0, 3)
            ax.set_ylim(0, 6)
            ax.set_xlabel("t")
            ax.set_ylabel("f(t)")
            ax.set_title("Área bajo la curva contenida en un rectángulo")
            ax.grid(alpha=0.3)
            ax.legend()

            ax.tick_params(axis="x", pad=20)
            fig.tight_layout()
            st.pyplot(fig, use_container_width=False)
            plt.close(fig)

            # Expresión del área
            st.markdown("**Área bajo la curva:**")
            st.latex(r"\int_x^{x+h} f(t)\,dt")

            st.markdown("**Área del rectángulo contenedor:**")
            st.latex(r"h\cdot f(x+h)")

            st.write(
                r"Como vemos, el área bajo la curva es aproximadamente igual al área del rectángulo contenedor, "
            )

            st.latex(
                r"F(x+h)-F(x)\approx h\cdot f(x+h)"
            )

            st.latex(
                r"f(x+h)\approx\frac{F(x+h)-F(x)}{h}"
            )

            st.write( 
                r"Y a medida que $h$ tiende a cero, la aproximación se vuelve más precisa. "
            )

            h_pequeno = 0.3
            x2 = x0 + h_pequeno

            # SEGUNDA GRÁFICA: INTERVALO MÁS PEQUEÑO

            fig, ax = plt.subplots(figsize=(9, 5))

            ax.plot(t, f(t), color="blue", linewidth=2, label="f(t) = t² + 1")

            # Área bajo la curva
            t_area_pequena = np.linspace(x0, x2, 200)
            ax.fill_between(
                t_area_pequena,
                f(t_area_pequena),
                0,
                color="skyblue",
                alpha=0.6,
                label="Área bajo la curva"
            )

            # Rectángulo contenedor
            ax.bar(
                x0,
                f(x2),
                width=h_pequeno,
                align="edge",
                color="orange",
                alpha=0.2,
                edgecolor="darkorange",
                linewidth=2,
                label="Rectángulo contenedor"
            )

            # Límites del intervalo
            ax.axvline(x0, color="black", linestyle="--", alpha=0.7)
            ax.axvline(x2, color="black", linestyle="--", alpha=0.7)

            # Etiquetas del eje x
            ax.set_xticks([0, x0, x2, 3])
            ax.set_xticklabels(["0", r"$x$", r"$x+h$", "3"])

            ax.set_xlim(0, 3)
            ax.set_ylim(0, 6)
            ax.set_xlabel("t")
            ax.set_ylabel("f(t)")
            ax.set_title(f"Área bajo la curva con h = {h_pequeno}")
            ax.grid(alpha=0.3)
            ax.legend()

            fig.tight_layout()
            st.pyplot(fig, use_container_width=False)
            plt.close(fig)

            st.write("O sea que:")

            st.latex(
                r"\lim_{h\to 0} f(x+h) = \lim_{h\to 0} \frac{F(x+h)-F(x)}{h}"
            )

            st.latex(
                r"f(x) = F'(x)"
            )

            st.write(
                r"Por lo que la derivada de la función $F$ es la función original $f$."
            )

            st.write(
                "Pero esto solo fue una demostración intuitiva, la demostración formal se encuentra en el teorema fundamental del cálculo."
            )

        with st.expander("3. Teorema fundamental del cálculo"):

            st.write(
                "## Primer teorema fundamental del cálculo"
            )
            
            st.write(
                r"El primer teorema fundamental del cálculo establece que si $f$ es una función continua en un intervalo $[a,b]$, y definimos la función "
                r"$F$ como el área bajo la curva de $f$ desde $a$ hasta $x$, entonces $F$ es derivable en $(a,b)$ y su derivada es $f$."
            )

            st.latex(
                r"F(x)=\int_a^x f(t)dt \implies F'(x)=f(x)"
            )

            st.write(
                "**Demostración:**"
            )

            st.write(
                r"Sea $F(x)=\int_a^x f(t)dt$. Para demostrar que $F$ es derivable en $(a,b)$, consideremos el límite del cociente incremental:"
            )

            st.latex(
                r"\lim_{h\to 0}\frac{F(x+h)-F(x)}{h}=\lim_{h\to 0}\frac{\int_a^{x+h} f(t)dt - \int_a^x f(t)dt}{h}"
            )

            st.latex(
                r"=\lim_{h\to 0}\frac{\int_x^{x+h} f(t)dt}{h}"
            )

            st.write(
                r"Como $f$ es continua en $[x,x+h]$, por el teorema del valor medio para integrales, existe un punto $c\in[x,x+h]$ tal que:"
            )

            st.latex(
                r"\int_x^{x+h} f(t)dt = f(c)\cdot h"
            )

            st.latex(
                r"\lim_{h\to 0}\frac{\int_x^{x+h} f(t)dt}{h} = \lim_{h\to 0}\frac{f(c)\cdot h}{h} = \lim_{h\to 0} f(c)"
            )

            st.write(
                r"Y como $c\in[x,x+h]$ y $h\to 0$, entonces $c\to x$, por lo que:"
            )

            st.latex(
                r"\lim_{h\to 0} f(c) = f(x)"
            )

            st.write(
                r"Esto significa que la integral definida de una función continua puede ser calculada usando su antiderivada."
            )

            st.write(
                "## Segundo teorema fundamental del cálculo"
            )

            st.write(
                r"El segundo teorema fundamental del cálculo establece que si $f$ es una función continua en un intervalo $[a,b]$, y $F$ es una antiderivada de $f$, "
                r"entonces la integral definida de $f$ desde $a$ hasta $b$ puede ser calculada usando $F$."
            )

            st.latex(
                r"\int_a^b f(x)dx = F(b)-F(a)"
            )

            st.write(
                "**Demostración:**"
            )

            st.write(
                r"Sea $F$ una antiderivada de $f$, es decir, $F'(x)=f(x)$. Por el primer teorema fundamental del cálculo, Y sea G que cumple que: "
            )

            st.latex(
                r"G(x)=\int_a^x f(t)dt"
            )

            st.write(
                r"Entonces $G$ y $F$ difieren en una constante, es decir, $F(x) = G(x) + C$. "
                r"Evaluando:"
            )

            st.write(
                r"Si $x=a$:"
            )

            st.latex(
                r"F(a) = G(a) + C \implies F(a) = \int_a^a f(t)dt + C = 0 + C = C \implies C = F(a)"
            )

            st.write(
                r"Si $x=b$:"
            )

            st.latex(
                r"F(b) = G(b) + C \implies F(b) = \int_a^b f(t)dt + C \implies \int_a^b f(t)dt = F(b) - C = F(b) - F(a)"
            )

            st.latex(
                r"\int_a^b f(x)dx = F(b)-F(a)"
            )

        with st.expander("4. Reglas de integración"):

            st.write(
                r"Las siguientes reglas, se deducen de que la integral es la operación inversa de la derivada. Si $f$ y $g$ son funciones integrables, entonces:"
            )

            st.latex(
                r"\int (f+g)dx = \int f dx + \int g dx"
            )

            st.latex(
                r"\int (f-g)dx = \int f dx - \int g dx"
            )

            st.latex(
                r"\int c\cdot f dx = c\cdot \int f dx,\quad c\in \mathbb{R}"
            )

            st.write(
                r"Si $f$ es integrable y $g$ es derivable, entonces la composición $f\circ g$ es integrable y se cumple la regla de sustitución:"
            )

            st.latex(
                r"\int f(g(x))g'(x)dx = \int f(u)du,\quad u=g(x)"
            )

            st.write(
                "En una integral definida, la regla de sustitución se expresa como:"
            )

            st.latex(
                r"\int_a^b f(g(x))g'(x)dx = \int_{g(a)}^{g(b)} f(u)du,\quad u=g(x)"
            )

            st.write(
                r"Si $f$ y $g$ son funciones integrables, entonces se cumple la regla de integración por partes:"
            )

            st.latex(
                r"\int f(x)g'(x)dx = f(x)g(x) - \int f'(x)g(x)dx"
            )

        with st.expander("5. Integrales de funciones elementales"):

            st.write(
                r"Las siguientes operaciones, se deducen de que la integral es la operación inversa de la derivada y las reglas de integración:"
            )

            st.latex(
                r"\int x^n dx = \frac{x^{n+1}}{n+1} + C,\quad n\neq -1"
            )

            st.latex(
                r"\int x^{-1} dx = \ln|x| + C"
            )

            st.latex(
                r"\int \sin(x) dx = -\cos(x) + C"
            )

            st.latex(
                r"\int \cos(x) dx = \sin(x) + C"
            )

            st.latex(
                r"\int \tan(x) dx = -\ln|\cos(x)| + C"
            )

            st.latex(
                r"\int \cot(x) dx = \ln|\sin(x)| + C"
            )

            st.latex(
                r"\int \sec(x) dx = \ln|\sec(x)+\tan(x)| + C"
            )

            st.latex(
                r"\int \csc(x) dx = -\ln|\csc(x)+\cot(x)| + C"
            )

            st.latex(
                r"\int e^x dx = e^x + C"
            )

            st.latex(
                r"\int a^x dx = \frac{a^x}{\ln(a)} + C,\quad a>0,\ a\neq 1"
            )

            st.latex(
                r"\int \ln(x) dx = x(\ln(x)-1) + C,\quad x>0"
            )

        with st.expander("6. Integrales impropias"):

            st.write(
                r"Una integral impropia es una integral en la que el intervalo de integración es infinito o la función a integrar tiene una discontinuidad en el intervalo de integración."
            )

            st.write(
                r"Por ejemplo, la integral:"
            )

            st.latex(
                r"\int_1^{\infty} \frac{1}{x^2} dx"
            )

            st.write(
                r"Es una integral impropia porque el intervalo de integración es infinito. Para calcularla, se toma el límite:"
            )

            st.latex(
                r"\int_1^{\infty} \frac{1}{x^2} dx = \lim_{b\to\infty} \int_1^b \frac{1}{x^2} dx"
            )

            st.latex(
                r"= \lim_{b\to\infty} \left[-\frac{1}{x}\right]_1^b = \lim_{b\to\infty} \left(-\frac{1}{b} + 1\right) = 1"
            )

            st.write(
                r"Por lo que la integral impropia converge a 1."
            )

            st.write(
                r"Otro ejemplo de integral impropia es:"
            )

            st.latex(
                r"\int_0^1 \frac{1}{\sqrt{x}} dx"
            )

            st.write(
                r"Es una integral impropia porque la función a integrar tiene una discontinuidad en el intervalo de integración, ya que $\frac{1}{\sqrt{x}}$ no está definida en $x=0$. "
                r"Para calcularla, se toma el límite:"
            )

            st.latex(
                r"\int_0^1 \frac{1}{\sqrt{x}} dx = \lim_{a\to 0^+} \int_a^1 \frac{1}{\sqrt{x}} dx"
            )

            st.latex(
                r"= \lim_{a\to 0^+} \left[2\sqrt{x}\right]_a^1 = \lim_{a\to 0^+} (2 - 2\sqrt{a}) = 2"
            )

            st.write(
                r"Por lo que la integral impropia converge a 2."
            )

            st.write(
                r"Sin embargo, no todas las integrales impropias convergen. Por ejemplo, la integral:"
            )

            st.latex(
                r"\int_0^1 \frac{1}{x} dx"
            )

            st.write(
                r"Es una integral impropia porque la función a integrar tiene una discontinuidad en el intervalo de integración, ya que $\frac{1}{x}$ no está definida en $x=0$. "
                r"Para calcularla, se toma el límite:"
            )

            st.latex(
                r"\int_0^1 \frac{1}{x} dx = \lim_{a\to 0^+} \int_a^1 \frac{1}{x} dx"
            )

            st.latex(
                r"= \lim_{a\to 0^+} \left[\ln|x|\right]_a^1 = \lim_{a\to 0^+} (0 - \ln(a)) = \infty"
            )

            st.write(
                r"Por lo que la integral impropia diverge."
            )

            st.write(
                r"Hay casos en que las discontinuidades no están en los límites de integración, y hay que considerar el límite desde ambos lados, por ejemplo:"
            )

            st.latex(
                r"\int_{-2}^1 \frac{1}{x^2} dx"
            )

            st.write(
                r"Es una integral impropia porque la función a integrar tiene una discontinuidad en el intervalo de integración, ya que $\frac{1}{x^2}$ no está definida en $x=0$. "
            )

            st.write(
                "Si intentamos calcularla directamente, obtenemos:"
            )

            st.latex(
                r"\int_{-2}^1 \frac{1}{x^2} dx = \left[-\frac{1}{x}\right]_{-2}^1 = -1 - \frac{1}{2} = -\frac{3}{2}"
            )

            st.write(
                r"Cosa que no tiene sentido, ya que la integral de una función positiva no puede ser negativa. Por lo que para calcularla, "
                r"se toma el límite desde ambos lados:"
            )

            st.latex(
                r"\int_{-2}^1 \frac{1}{x^2} dx = \lim_{a\to 0^-} \int_{-2}^a \frac{1}{x^2} dx + \lim_{b\to 0^+} \int_b^1 \frac{1}{x^2} dx"
            )

            st.latex(
                r"= \lim_{a\to 0^-} \left[-\frac{1}{x}\right]_{-2}^a + \lim_{b\to 0^+} \left[-\frac{1}{x}\right]_b^1"
            )

            st.latex(
                r"= \lim_{a\to 0^-} \left(-\frac{1}{a} + \frac{1}{2}\right) + \lim_{b\to 0^+} \left(-1 + \frac{1}{b}\right) = \infty + \infty = \infty"
            )

            st.write(
                r"Por lo que la integral impropia diverge."
            )

        with st.expander("7. Métodos numéricos de integración"):

            st.write(
                r"Existen varios métodos numéricos para aproximar el valor de una integral definida en caso esta sea muy complicada"
                r", entre ellos se encuentran:"
            )

            st.write(
                r"# 1. Suma de Riemann izquierda y derecha"
            )

            st.write(
                r"Para aproximar la integral definida de una función $f$ en un intervalo $[a,b]$, se puede dividir el intervalo en $n$ "
                r"subintervalos de igual longitud $\Delta x = \frac{b-a}{n}$, y luego sumar las áreas de los rectángulos formados por la función "
                r"en los extremos izquierdo o derecho de cada subintervalo."
            )

            st.write(
                r"Para la suma de Riemann izquierda, se toma el valor de la función en el extremo izquierdo de cada subintervalo, mientras que para"
                r" la suma de Riemann derecha, se toma el valor de la función en el extremo derecho."
            )

            st.write(
                r"Si $x_i = a + i\Delta x$ para $i=0,1,\ldots,n$, entonces la suma de Riemann izquierda se expresa como:"
            )

            st.latex(
                r"\sum_{i=0}^{n-1} f(x_i) \Delta x"
            )

            st.write(
                r"Y la suma de Riemann derecha se expresa como:"
            )

            st.latex(
                r"\sum_{i=1}^{n} f(x_i) \Delta x"
            )

            st.write(
                "**Ejemplo:**"
            )

            st.write(
                "Calculemos la integral:"
            )

            st.latex(
                r"\int_0^{3\pi} \frac{x\cos(x)}{\ln(x+1)} dx"
            )

            # Número de rectángulos
            n = 30

            st.write(
                r"Usemos la suma de Riemann con " + str(n) + " particiones:"
            )

            # Definición de la función
            def f(x):
                x = np.asarray(x, dtype=float)
                resultado = np.ones_like(x)

                mascara = x != 0
                resultado[mascara] = (
                    x[mascara] * np.cos(x[mascara]) / np.log1p(x[mascara])
                )

                return resultado

            # Intervalo de integración
            a = 0
            b = 3 * np.pi

            # Partición del intervalo
            dx = (b - a) / n
            puntos = np.linspace(a, b, n + 1)

            # Valores de la función
            x = np.linspace(a, b, 1000)
            y = f(x)

            # Alturas para las sumas izquierda y derecha
            alturas_izquierda = f(puntos[:-1])
            alturas_derecha = f(puntos[1:])

            # Cálculo de las sumas
            suma_izquierda = np.sum(alturas_izquierda) * dx
            suma_derecha = np.sum(alturas_derecha) * dx


            # GRÁFICA 1: SUMA DE RIEMANN IZQUIERDA

            fig, ax = plt.subplots(figsize=(10, 5))

            ax.plot(x, y, color="blue", linewidth=2, label="f(x)")

            ax.bar(
                puntos[:-1],
                alturas_izquierda,
                width=dx,
                align="edge",
                alpha=0.3,
                edgecolor="black",
                color="skyblue",
                label="Rectángulos izquierdos"
            )

            ax.axhline(0, color="black", linewidth=0.8)

            ax.set_xlim(a, b)
            ax.set_xlabel("x")
            ax.set_ylabel("f(x)")
            ax.set_title("Suma de Riemann izquierda")
            ax.grid(alpha=0.3)
            ax.legend()

            fig.tight_layout()
            st.pyplot(fig, use_container_width=False)
            plt.close(fig)

            st.metric("Aproximación izquierda", f"{suma_izquierda:.8f}")


            # GRÁFICA 2: SUMA DE RIEMANN DERECHA

            fig, ax = plt.subplots(figsize=(10, 5))

            ax.plot(x, y, color="blue", linewidth=2, label="f(x)")

            ax.bar(
                puntos[:-1],
                alturas_derecha,
                width=dx,
                align="edge",
                alpha=0.3,
                edgecolor="black",
                color="orange",
                label="Rectángulos derechos"
            )

            ax.axhline(0, color="black", linewidth=0.8)

            ax.set_xlim(a, b)
            ax.set_xlabel("x")
            ax.set_ylabel("f(x)")
            ax.set_title("Suma de Riemann derecha")
            ax.grid(alpha=0.3)
            ax.legend()

            fig.tight_layout()
            st.pyplot(fig, use_container_width=False)
            plt.close(fig)

            st.metric("Aproximación derecha", f"{suma_derecha:.8f}")


            st.write(
                r"# 2. Método del trapecio"
            )

            st.write(
                r"Este método consiste en aproximar el área con trapecios en lugar de rectángulos, igual para una función $f$ en un intervalo $[a,b]$ "
                r"dividimos el intervalo en $n$ subintervalos de igual longitud $\Delta x = \frac{b-a}{n}$ o sea $x_i = a + i\Delta x$ para $i=0,1,\ldots,n$"
                r", cuyas áreas de los trapecios formados será:"
            )

            st.latex(
                r"Area = \left(\frac{x_i+x_{i+1}}{2}\right)\Delta x"
            )

            st.write(
                "A la hora de sumarlos, se sumarán 2 veces todos los valores excepto el primero y último, por lo que la suma expresa como:"
            )

            st.latex(
                r"\left(f(x_0) + 2\sum_{i=1}^{n-1} f(x_i) + f(x_n)\right) \frac{\Delta x}{2}"
            )

            st.write(
                "**Ejemplo:**"
            )

            st.write(
                "Calculemos la integral:"
            )

            st.latex(
                r"\int_0^{3\pi} \frac{x\cos(x)}{\ln(x+1)} dx"
            )

            st.write(
                r"Usemos el método del trapecio con " + str(n) + " particiones:"
            )

            # MÉTODO DEL TRAPECIO

            # Partición del intervalo
            dx = (b - a) / n
            puntos = np.linspace(a, b, n + 1)

            # Evaluación de la función en los extremos
            alturas = f(puntos)

            # Cálculo de la aproximación
            suma_trapecios = (dx / 2) * (
                alturas[0]
                + 2 * np.sum(alturas[1:-1])
                + alturas[-1]
            )

            # Gráfica
            fig, ax = plt.subplots(figsize=(10, 5))

            ax.plot(x, y, color="blue", linewidth=2, label="f(x)")

            # Dibujar los trapecios
            for i in range(n):
                ax.fill(
                    [puntos[i], puntos[i], puntos[i+1], puntos[i+1]],
                    [0, alturas[i], alturas[i+1], 0],
                    color="skyblue",
                    alpha=0.3,
                    edgecolor="black"
                )

            # Dibujar los segmentos que unen los extremos
            ax.plot(
                puntos,
                alturas,
                color="darkorange",
                marker="o",
                markersize=3,
                linewidth=1.5,
                label="Aproximación lineal"
            )

            ax.axhline(0, color="black", linewidth=0.8)

            ax.set_xlim(a, b)
            ax.set_xlabel("x")
            ax.set_ylabel("f(x)")
            ax.set_title("Método del trapecio")
            ax.grid(alpha=0.3)
            ax.legend()

            fig.tight_layout()
            st.pyplot(fig, use_container_width=False)
            plt.close(fig)

            # Mostrar resultado
            st.metric(
                "Aproximación por el método del trapecio",
                f"{suma_trapecios:.8f}"
            )

            st.write(
                r"# 3. Método de Simpson"
            )

            st.write(
                r"Este método se aprovecha de lo fácil que es integrar funciones parabólicas, por lo que primero si tenemos la función $f$ en un intervalo $[a,b]$ "
                r"dividimos el intervalo en $n$ subintervalos de igual longitud $\Delta x = \frac{b-a}{n}$ o sea $x_i = a + i\Delta x$ para $i=0,1,\ldots,n$, "
                r"y en este caso $n$ debe ser par."
            )

            st.write(
                r"Para cada trio de puntos $x_{i-1}, x_i, x_{i+1}$ hay que interpolar una función cuadrática, esta sería:"
            )

            st.latex(
                r"P_i(x) = f(x_{i-1})\frac{(x-x_i)(x-x_{i+1})}{(x_{i-1}-x_i)(x_{i-1}-x_{i+1})} + f(x_i)\frac{(x-x_{i-1})(x-x_{i+1})}{(x_i-x_{i-1})(x_i-x_{i+1})} + f(x_{i+1})\frac{(x-x_{i-1})(x-x_i)}{(x_{i+1}-x_{i-1})(x_{i+1}-x_i)}"
            )

            st.write(
                r"$P_i$ es una función cuadrática que pasa por los puntos $x_{i-1}, x_i, x_{i+1}$, por lo que es fácil de integrar:"
            )

            st.latex(
                r"\int_{x_{i-1}}^{x_{i+1}} P_i(x)dx = \frac{x_{i+1}-x_{i-1}}{6}[f(x_{i-1} + 4f(x_i) + f(x_{i+1}))]"
            )

            st.write(
                r"Por lo que la suma de los $P_i(x)$ será la aproximación de la integral:"
            )

            st.latex(
                r"\int_a^b f(x)\,dx \approx \frac{\Delta x}{3}\left[f(x_0) + 4\sum_{k=1}^{n/2} f(x_{2k-1}) + 2\sum_{k=1}^{n/2} f(x_{2k}) + f(x_n)\right]"
            )

            st.write(
                "**Ejemplo:**"
            )

            st.write(
                "Calculemos la integral:"
            )

            st.latex(
                r"\int_0^{3\pi} \frac{x\cos(x)}{\ln(x+1)} dx"
            )

            st.write(
                r"Usemos el método des Simpson con " + str(n) + " particiones:"
            )

            # Partición del intervalo
            dx = (b - a) / n
            puntos = np.linspace(a, b, n + 1)

            # Evaluación de la función
            alturas = f(puntos)

            # Suma de los términos impares
            suma_impares = np.sum(alturas[1:-1:2])

            # Suma de los términos pares
            suma_pares = np.sum(alturas[2:-1:2])

            # Aproximación mediante Simpson
            suma_simpson = (dx / 3) * (
                alturas[0]
                + 4 * suma_impares
                + 2 * suma_pares
                + alturas[-1]
            )

            # Gráfica
            fig, ax = plt.subplots(figsize=(10, 5))

            ax.plot(
                x, y,
                color="blue",
                linewidth=2,
                label="f(x)"
            )

            # Dibujar las parábolas interpolantes por pares
            for i in range(0, n, 2):
                xp = puntos[i:i+3]
                yp = alturas[i:i+3]

                # Polinomio interpolante de grado 2
                coeficientes = np.polyfit(xp, yp, 2)
                polinomio = np.poly1d(coeficientes)

                xx = np.linspace(xp[0], xp[-1], 100)

                ax.plot(
                    xx,
                    polinomio(xx),
                    color="darkorange",
                    linewidth=1.5
                )

                ax.fill_between(
                    xx,
                    polinomio(xx),
                    0,
                    alpha=0.2,
                    color="orange",
                    edgecolor="black"
                )

            # Puntos utilizados
            ax.scatter(
                puntos,
                alturas,
                color="red",
                s=15,
                zorder=3,
                label="Puntos de interpolación"
            )

            ax.axhline(0, color="black", linewidth=0.8)

            ax.set_xlim(a, b)
            ax.set_xlabel("x")
            ax.set_ylabel("f(x)")
            ax.set_title("Método de Simpson 1/3")
            ax.grid(alpha=0.3)
            ax.legend()

            fig.tight_layout()
            st.pyplot(fig, use_container_width=False)
            plt.close(fig)

            # Mostrar resultado
            st.metric(
                "Aproximación por el método de Simpson",
                f"{suma_simpson:.8f}"
            )

    # PESTAÑA SERIES
    with pestanas[5]:
        st.subheader("Series")

        with st.expander("1. Sucesiones y sumas parciales"):

            st.write(
                "Una serie es una suma de infinitos términos:"
            )

            st.latex(
                r"S = \sum_{n=0}^{\infty} a_n = a_0 + a_1 + a_2 + \dots"
            )

            st.write(
                "Esto no lo podemos sumar de la misma forma que una suma finita, para esto definimos las sumas parciales:"
            )

            st.latex(
                r"S_n = \sum_{k=0}^{n} a_k"
            )

            st.write(
                "Por lo que la suma infinita es el límite de las sumas parciales"
            )

            st.latex(
                r"S = \lim_{n\to\infty} S_n"
            )

            st.write(
                r"Por lo que se dice que el límite de la suma converge si el límite existe y es finito, sino, se dice que diverge."
            )

            st.write(
                r"Una condición necesaria, pero no suficiente para que una suma $\sum_{n=0}^{\infty}a_n$ converja es:"
            )

            st.latex(
                r"\lim_{n\to\infty}a_n = 0"
            )

            st.write(
                "Por ejemplo, la suma"
            )

            st.latex(
                r"\sum_{n=1}^{\infty} \frac{n}{n+1}"
            )

            st.write(
                r"diverge, porque el límite de los elementos es $1$, otro ejemplo, en la suma:"
            )

            st.latex(
                r"\sum_{n=1}^{\infty} \frac{1}{n}"
            )

            st.write(
                r"Pese a que los elementos tienden a $0$, la suma diverge."
            )

        with st.expander("2. Series convergentes, divergentes y absolutamente convergentes"):

            st.write(
                r"La una serie $\sum_{n=0}^{\infty} a_n$ es convergente si:"
            )

            st.latex(
                r"\forall \varepsilon>0, \exists N\in\mathbb{N} : \left| \sum_{n=N}^{\infty} a_n \right| < \varepsilon"
            )

            st.write(
                "Aunque en otros lugares a esto se llama el criterio de Cauchy."
            )

            st.write(
                r"Sean las series $\sum_{n=0}^{\infty} a_n = M$ y $\sum_{n=0}^{\infty} b_n = N$ convergentes, estas cumplen las siguientes propiedades:"
            )

            st.latex(
                r"\sum_{n=0}^{\infty} a_n \pm \sum_{n=0}^{\infty} b_n = \sum_{n=0}^{\infty} (a_n \pm b_n) = M \pm N"
            )

            st.latex(
                r"c\in\mathbb{R}: c\sum_{n=0}^{\infty} a_n = \sum_{n=0}^{\infty} ca_n = cM"
            )

            st.write(
                r"Ahora, se dice que la suma $\sum_{n=0}^{\infty}a_n$ es absolutamente convergente si la suma"
            )

            st.latex(
                r"\sum_{n=0}^{\infty}|a_n|"
            )

            st.write(
                "converge."
            )

            st.write(
                r"Es evidente que una suma absolutamente convergente es convergente, si la suma $\sum_{n=0}^{\infty}|a_n|$ es convergente, entonces:"
            )

            st.latex(
                r"\forall \varepsilon>0, \exists N\in\mathbb{N} : \left| \sum_{n=N}^{\infty} |a_n| \right| = \sum_{n=N}^{\infty} |a_n| < \varepsilon"
            )

            st.write(
                "Por desigualdad triangular:"
            )

            st.latex(
                r"\left| \sum_{n=N}^{\infty}a_n \right| \leq \sum_{n=N}^{\infty}|a_n| < \varepsilon"
            )

            st.latex(
                r"\left| \sum_{n=N}^{\infty}a_n \right| < \varepsilon"
            )

            st.write(
                "Por lo que la convergencia queda demostrada."
            )

            st.write(
                r"Este tipo de sumas tienen otras propiedades adicionales, sean $\sum_{n=0}^{\infty} a_n = M$ y $\sum_{n=0}^{\infty} b_n = N$ absolutamente"
                r" convergentes:"
            )

            st.write(
                r"1. Sea $\sigma(n)$ un reordenamiento de los índices $n$, no afecta el resultado de la suma, o sea:"
            )

            st.latex(
                r"\sum_{n=0}^{\infty} a_{\sigma(n)} = M"
            )

            st.write(
                "2."
            )

            st.latex(
                r"\left( \sum_{n=0}^{\infty} a_n \right) \left( \sum_{n=0}^{\infty} b_n \right) = \sum_{n=0}^{\infty} \sum_{k=0}^{n} a_{n-k}b_k = MN"
            )

        with st.expander("3. Series conocidas"):

            st.write(
                "La serie geométrica:"
            )

            st.latex(
                r"\sum_{n=0}^{\infty} a^n"
            )

            st.write(
                r"Es absolutamente convergente si y solo si $|a|<1$."
            )

            st.write(
                "**Demostración:**"
            )

            st.latex(
                r"S_n = \sum_{k=0}^{n} a^k = \frac{a^{n+1}-1}{a-1}"
            )

            st.latex(
                r"\lim_{n\to\infty}S_n = \lim_{n\to\infty}\frac{a^{n+1}-1}{a-1}"
            )

            st.write(
                r"Sabemos que la suma para $|a|\geq 1$ diverge, y el límite anterior es infinito, pero si $|a|<1$:"
            )

            st.latex(
                r"\lim_{n\to\infty}S_n = \lim_{n\to\infty}\frac{a^{n+1}-1}{a-1} = \frac{0-1}{a-1} = \frac{1}{1-a}"
            )

            st.write(
                "El cual es un valor finito."
            )

            st.write(
                "También está la serie armónica:"
            )

            st.latex(
                r"\sum_{n=1}^{\infty} \frac{1}{n}"
            )

            st.write(
                "Esta suma diverge"
            )

            st.write(
                "**Demostración:**"
            )

            st.write(
                "Para esto hay que negar la definición, o sea, demostrar:"
            )

            st.latex(
                r"\exists \varepsilon_0>0, \forall N\in\mathbb{N} : \left| \sum_{n=N}^{\infty} \frac{1}{n} \right| \geq \varepsilon_0"
            )

            st.write(
                r"Asignemos $\varepsilon_0 = \frac{1}{2}$, y sea $N\in\mathbb{N}$"
            )

            st.latex(
                r"\sum_{n=N+1}^{2N} \frac{1}{n} = \frac{1}{N+1} + \frac{1}{N+2} + \frac{1}{N+3} + \dots + \frac{1}{2N}"
            )

            st.latex(
                r"\geq \underbrace{\frac{1}{2N} + \frac{1}{2N} + \frac{1}{2N} + \dots + \frac{1}{2N}}_{N\text{ términos}} = \frac{N}{2N} = \frac{1}{2}"
            )

            st.write(
                "Entonces, como los términos de la suma son positivos:"
            )

            st.latex(
                r"\sum_{n=N}^{\infty} \frac{1}{n} \geq \sum_{n=N+1}^{2N} \frac{1}{n} = \frac{1}{2} = \varepsilon_0"
            )

            st.write(
                r"O sea que para cualquier $N$, la \"cola\" de la suma siempre será mayor que nuestro epsilon, por lo que queda demostrado que diverge."
            )

        with st.expander("4. Criterios de convergencia"):

            st.write(
                "# Comparación directa"
            )

            st.write(
                r"Si se tiene una serie de la cual se sabe si es convergente o no, se puede usar para saber la convergencia de otra serie:"
            )

            st.write(
                r"Sean $0 \leq a_n \leq b_n$:"
            )

            st.write(
                r"- Si $\sum_{n=0}^{\infty} b_n$ converge, entonces $\sum_{n=0}^{\infty} a_n$ también converge."
            )

            st.write(
                r"- Si $\sum_{n=0}^{\infty} a_n$ diverge, entonces $\sum_{n=0}^{\infty} b_n$ también diverge."
            )

            st.write(
                "# Comparación por límite"
            )

            st.write(
                r"Si los elementos de dos series difieren por un factor multiplicativo, eso puede indicar que comparten convergencia:"
            )

            st.write(
                r"Sean $a_n,b_n>0$, si:"
            )

            st.latex(
                r"\lim_{n\to\infty}\frac{a_n}{b_n} = c"
            )

            st.write(
                r"- Si $0<c<\infty$, entonces las series $\sum_{n=0}^{\infty} a_n$ y $\sum_{n=0}^{\infty} b_n$ o ambas convergen o ambas divergen."
            )

            st.write(
                r"- Si $c=0$ y $\sum_{n=0}^{\infty} a_n$ converge, entonces $\sum_{n=0}^{\infty} b_n$ también converge."
            )

            st.write(
                r"- Si $c=\infty$ y $\sum_{n=0}^{\infty} b_n$ diverge, entonces $\sum_{n=0}^{\infty} a_n$ también diverge."
            )

            st.write(
                "# Criterio del cociente o D'Alembert"
            )

            st.write(
                r"Sea la serie $\sum_{n=0}^{\infty} a_n$, y:"
            )

            st.latex(
                r"\lim_{n\to\infty}\left| \frac{a_{n+1}}{a_n} \right| = L"
            )

            st.write(
                r"- Si $L<1$ entonces $\sum_{n=0}^{\infty} a_n$ converge absolutamente."
            )

            st.write(
                r"- Si $L>1$ entonces $\sum_{n=0}^{\infty} a_n$ diverge."
            )

            st.write(
                r"- Si $L=1$ entonces no se decide."
            )

            st.write(
                "# Criterio de la raíz o Cauchy"
            )

            st.write(
                r"Sea la serie $\sum_{n=0}^{\infty} a_n$, y:"
            )

            st.latex(
                r"\lim_{n\to\infty}\sqrt[n]{\left| a_n \right|} = L"
            )

            st.write(
                r"- Si $L<1$ entonces $\sum_{n=0}^{\infty} a_n$ converge."
            )

            st.write(
                r"- Si $L>1$ entonces $\sum_{n=0}^{\infty} a_n$ diverge."
            )

            st.write(
                r"- Si $L=1$ entonces no se decide."
            )

            st.write(
                "# Criterio de la integral"
            )

            st.write(
                r"Sea la integral impropia $\int_{1}^{\infty} f(x)dx$ dónde $f$ es una función positiva y decreciente en $\left[ 1,\infty \right>$, "
                r"entonces la suma $\sum_{n=1}^{\infty} f(n)$ comparte la convergencia de dicha integral."
            )

            st.write(
                "# Criterio de Leibninz"
            )

            st.write(
                r"Si la sucesión $(a_n)$ es monótona y $\lim_{n\to\infty} a_n = 0$, entonces la serie:"
            )

            st.latex(
                r"\sum_{n=0}^{\infty} (-1)^{n}a_n"
            )

            st.write(
                "converge, aunque no necesariamente converge absolutamente."
            )

