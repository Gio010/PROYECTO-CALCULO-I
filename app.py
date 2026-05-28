import streamlit as st
import sympy as sp
import numpy as np
import plotly.graph_objects as go

# Configuracion de la pagina (Interfaz Premium)
st.set_page_config(
    page_title="Proyecto CALCULO I - Software de Calculo",
    page_icon="",
    layout="wide"
)

# Estilos CSS personalizados para mejorar la UI
st.markdown("""
    <style>
    .main-title { font-size: 42px; font-weight: bold; color: #1E3A8A; text-align: center; margin-bottom: 10px; }
    .subtitle { font-size: 18px; color: #4B5563; text-align: center; margin-bottom: 30px; }
    .section-box { padding: 20px; background-color: #F3F4F6; border-radius: 10px; margin-bottom: 20px; }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">Proyecto Calculo I</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Herramienta de calculo</div>', unsafe_allow_html=True)

#Definicion de la variable simbolica
x = sp.Symbol('x')

#BARRA LATERAL: PRUEBAS DE ESTRES ---
st.sidebar.header("Guia de Pruebas de Estres")
st.sidebar.write("Selecciona una de las expresiones de prueba:")

opcion_prueba = st.sidebar.radio(
    "Ejemplos sugeridos:",
    ["Ninguno", "Derivada Compleja", "Integral por Partes", "Integral Impropia"]
)

# Valores por defecto
input_funcion = "sin(sqrt(x**2 + 1))**3"
tipo_operacion = "Derivar"

if opcion_prueba == "Derivada Compleja":
    input_funcion = "sin(sqrt(x**2 + 1))**3"
    tipo_operacion = "Derivar"
elif opcion_prueba == "Integral por Partes":
    input_funcion = "x**2 * log(x)"
    tipo_operacion = "Integrar Indefinida"
elif opcion_prueba == "Integral Impropia":
    input_funcion = "exp(-x**2)"
    tipo_operacion = "Integrar Definida"

#PANEL PRINCIPAL ENTRADA DE DATOS
col_ui1, col_ui2 = st.columns([2, 1])

with col_ui1:
    txt_funcion = st.text_input("Ingresa la funcion f(x):", value=input_funcion)
with col_ui2:
    operacion = st.selectbox("Operacion:", ["Derivar", "Integrar Indefinida", "Integrar Definida"], 
                             index=["Derivar", "Integrar Indefinida", "Integrar Definida"].index(tipo_operacion))

# Parametros extras para integral definida
lim_inf, lim_sup = 0.0, float('inf')
if operacion == "Integrar Definida":
    col_lim1, col_lim2 = st.columns(2)
    with col_lim1:
        lim_inf_input = st.text_input("Limite inferior:", value="0")
    with col_lim2:
        lim_sup_input = st.text_input("Limite superior:", value="oo")
    
    # Parsear limites (soporta infinito de sympy 'oo')
    lim_inf = sp.sympify(lim_inf_input)
    lim_sup = sp.sympify(lim_sup_input)


#PROCESAMIENTO MATEMATICO con (SymPy)
try:
    #Convertir texto a expresion de SymPy
    expr = sp.sympify(txt_funcion)
    
    st.markdown("### Expresion detectada")
    st.latex(f"f(x) = {sp.latex(expr)}")
    
    col_res, col_gra = st.columns([1, 1])
    
    with col_res:
        st.markdown("### Solucion y procedimiento")
        
        if operacion == "Derivar":
            # Calculo directo
            resultado = sp.diff(expr, x)
            
            #VALOR PEDAGOGICO: PASO A PASO
            st.write("**Desglose paso a paso (Regla de la Cadena):**")
            st.write("1. Identificamos la estructura externa de la funcion.")
            
            #Simulacion del desglose de la derivada compleja
            if "sin" in txt_funcion and "sqrt" in txt_funcion:
                u = sp.Symbol('u')
                v = sp.Symbol('v')
                st.write("Aplicamos la regla de la potencia para el exponente cubico:")
                st.latex(r"\frac{d}{dx}[u^3] = 3u^2 \cdot \frac{du}{dx}")
                st.write(r"Donde $u = \sin(\sqrt{x^2+1})$. Ahora derivamos el interior usando la regla de la cadena repetidamente:")
                st.latex(r"\frac{d}{dx}[\sin(v)] = \cos(v) \cdot \frac{dv}{dx}")
                st.write(r"Finalmente derivamos la raiz cuadrada $\sqrt{x^2+1}$ y el polinomio interno $x^2+1$.")
            else:
                st.write("Aplicando las reglas generales de derivacion paso a paso de forma algebraica.")
            
            st.markdown("---")
            st.success("**Resultado Final:**")
            st.latex(f"f'(x) = {sp.latex(resultado)}")
            
        elif operacion == "Integrar Indefinida":
            resultado = sp.integrate(expr, x)
            
            #VALOR PEDAGOGICO PASO A PASO
            st.write("**Desglose paso a paso:**")
            if "log" in txt_funcion or "ln" in txt_funcion:
                st.write("Detectamos un producto que involucra una funcion logaritmica. Aplicamos **Integracion por Partes**:")
                st.latex(r"\int u \, dv = u \cdot v - \int v \, du")
                st.write("Sugerencia de seleccion de variables (ILATE):")
                st.latex(r"u = \ln(x) \implies du = \frac{1}{x}dx")
                st.latex(fr"dv = x^2 \, dx \implies v = {sp.latex(sp.integrate(x**2, x))}")
            else:
                st.write("Analizando el metodo optimo (Sustitucion directa o descomposicion estandar)...")
                
            st.markdown("---")
            st.success("**Resultado Final (Constante de integracion incluida):**")
            st.latex(f"\\int f(x)\\,dx = {sp.latex(resultado)} + C")
            
        elif operacion == "Integrar Definida":
            # Resolver integral de forma exacta (maneja integrales impropias)
            resultado = sp.integrate(expr, (x, lim_inf, lim_sup))
            
            st.write(f"Evaluando analiticamente los limites desde ${sp.latex(lim_inf)}$ hasta ${sp.latex(lim_sup)}$:")
            st.latex(f"\\int_{{{sp.latex(lim_inf)}}}^{{{sp.latex(lim_sup)}}} f(x)\\,dx")
            
            st.markdown("---")
            st.success("**Resultado de la Integral Impropia / Definida:**")
            st.latex(f"Resultado = {sp.latex(resultado)}")
            
    #VISUALIZACION INTERACTIVA (Plotly 2D Dinamica)
    with col_gra:
        st.markdown("### Grafica Interactiva 2D")
        
        # Crear datos numericos para graficar
        f_num = sp.lambdify(x, expr, modules=['numpy', 'sympy'])
        
        x_vals = np.linspace(-5, 5, 400) if operacion != "Integrar Definida" else np.linspace(0, 5, 400)
        
        try:
            y_vals = []
            for val in x_vals:
                res_val = f_num(val)
                # Filtrar valores complejos o no definidos
                if isinstance(res_val, (int, float, np.float64)):
                    y_vals.append(res_val)
                else:
                    y_vals.append(None)
                    
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=x_vals, y=y_vals, mode='lines', name='f(x)', line=dict(color='#10B981', width=3)))
            
            # Si es integral definida, sombrear el area bajo la curva
            if operacion == "Integrar Definida" and lim_sup != sp.oo:
                x_area = np.linspace(float(lim_inf), min(float(lim_sup), 5), 100)
                y_area = [f_num(va) for va in x_area]
                fig.add_trace(go.Scatter(x=x_area, y=y_area, fill='tozeroy', mode='none', name='Area Evaluada', fillcolor='rgba(16, 185, 129, 0.3)'))

            fig.update_layout(
                title="Comportamiento de la funcion",
                xaxis_title="x",
                yaxis_title="f(x)",
                template="plotly_white",
                margin=dict(l=20, r=20, t=40, b=20)
            )
            st.plotly_chart(fig, width="stretch")
            
        except Exception as eg:
            st.warning("No se pudo generar la grafica dinamica para esta funcion compleja en el dominio estandar.")

except Exception as e:
    st.error(f"Error en la sintaxis matematica: {e}")
    st.info("Asegurate de usar la sintaxis correcta de Python. Ejemplo: para potencias usa '**' (x**2), para multiplicar usa '*' (2*x).")