
import streamlit as st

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
        - Derivadas laterales
        - Relación entre continuidad y derivabilidad

        ### 3. Integrales
        - Sumas de Riemann
        - Integral definida
        - Teorema fundamental del cálculo
        - Integrales impropias

        ### 4. Series
        - Sucesiones y sumas parciales
        - Series convergentes y divergentes
        - Series geométricas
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

    # PESTAÑA DERIVADAS
    with pestanas[3]:
        st.subheader("Derivadas")

    # PESTAÑA INTEGRALES
    with pestanas[4]:
        st.subheader("Integrales")

    # PESTAÑA SERIES
    with pestanas[5]:
        st.subheader("Series")
