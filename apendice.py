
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

            st.latex(
                r"\lim_{x\to 0}\frac{1 - \cos(x)}{x}=0"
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

                st.pyplot(fig1)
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

                st.pyplot(fig2)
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

                st.pyplot(fig)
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

    # PESTAÑA SERIES
    with pestanas[5]:
        st.subheader("Series")
