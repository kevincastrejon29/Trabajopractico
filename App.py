import streamlit as st
import numpy as np
import pandas as pd
import datetime 
import plotly.express as px
import libreria_funciones_proyecto1 as lf 
import libreria_clases_proyecto1 as lc



# 1. CONFIGURACIÓN PRINCIPAL DE LA PÁGINA
st.set_page_config(
    page_title="Portafolio Python - Fundamentals",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Definición de colores
color_verde = "#009A3F"
color_naranja = "#F39200"
color_gris = "#9D9D9C"

# 2. DISEÑO DEL MENÚ LATERAL (SIDEBAR)
st.sidebar.image("Logo.png", width=50)

st.sidebar.markdown(f"<h2 style='color: {color_verde};'>Navegación</h2>", unsafe_allow_html=True)

opcion = st.sidebar.selectbox(
    "Selecciona un módulo para explorar:",
    [
        "Home", 
        "Ejercicio 1: Flujo de Caja", 
        "Ejercicio 2: Registro NumPy", 
        "Ejercicio 3: Funciones", 
        "Ejercicio 4: Clases y CRUD"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("App version 1.0")

# 3. ENRUTAMIENTO Y DESARROLLO DE SECCIONES

if opcion == "Home":
    # --- SECCIÓN HOME ---
    col_espacio1, col_imagen, col_espacio2 = st.columns([1, 2, 1])
    with col_imagen:
        st.image("Logo DMC.png", width=200)
        
    st.markdown(f"<h1 style='text-align: center; color: {color_naranja};'>Proyecto Aplicado: Python Fundamentals</h1>", unsafe_allow_html=True)
    st.markdown(f"<h3 style='text-align: center; color: {color_gris};'>Transformación Digital y Optimización de Procesos</h3>", unsafe_allow_html=True)
    st.markdown("---")
    
    # Uso de columnas para estructurar visualmente la información
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown(f"<h3 style='color: {color_verde};'>Perfil Profesional</h3>", unsafe_allow_html=True)
        st.markdown("""
        * **Año:** 2026
        * **Nombre:** Kevin Yago Castrejón Sosa
        * **Formación:** Ingeniería Industrial - UPC
        * **Rol:** Data Analyst - People Analytics
        """)
        
    with col2:
        st.markdown(f"<h3 style='color: {color_verde};'>Acerca del Proyecto</h3>", unsafe_allow_html=True)
        st.markdown("""
        Esta aplicación interactiva ha sido desarrollada para consolidar los conocimientos base de programación. 
        El objetivo principal es demostrar la aplicación práctica de:
        
        * **Estructuras de datos y control de flujo.**
        * **Desarrollo y llamado de funciones.**
        * **Programación Orientada a Objetos (POO).**
        * **Desarrollo de interfaces interactivas para análisis de datos.**
        """)
        
    st.markdown("---")
    
    # --- NUEVA SECCIÓN: TECNOLOGÍAS UTILIZADAS ---
    st.markdown(f"<h3 style='text-align: center; color: {color_verde};'>Tecnologías y Herramientas Utilizadas</h3>", unsafe_allow_html=True)
    st.write("") # Espacio en blanco
    
    col_tech1, col_tech2, col_tech3 = st.columns(3)
    
    with col_tech1:
        st.markdown(f"<h5 style='color: {color_naranja};'>Lenguaje y Core</h5>", unsafe_allow_html=True)
        st.markdown("""
        * **Python:** Lógica de negocio, POO y control de flujo.
        * **Datetime:** Gestión y formateo de marcas de tiempo.
        """)
        
    with col_tech2:
        st.markdown(f"<h5 style='color: {color_naranja};'>Procesamiento de Datos</h5>", unsafe_allow_html=True)
        st.markdown("""
        * **NumPy:** Operaciones vectorizadas y matemáticas.
        * **Pandas:** Estructuración y manipulación de DataFrames.
        """)
        
    with col_tech3:
        st.markdown(f"<h5 style='color: {color_naranja};'>Frontend y Visualización</h5>", unsafe_allow_html=True)
        st.markdown("""
        * **Streamlit:** Interfaz de usuario (UI) y variables de estado.
        * **Plotly Express:** Gráficos dinámicos e interactivos.
        """)

    st.markdown("---")
    st.info("👈 Utiliza el menú lateral para navegar entre los diferentes ejercicios de la aplicación.")

elif opcion == "Ejercicio 1: Flujo de Caja":
    st.markdown(f"<h2 style='color: {color_verde};'>Ejercicio 1: Calculadora de Flujo de Caja</h2>", unsafe_allow_html=True)
    st.markdown("Registra los ingresos y gastos para calcular el saldo final de la operación.")
    
    # 1. Inicializar la memoria temporal (session_state) para guardar las transacciones
    if "historial_caja" not in st.session_state:
        st.session_state.historial_caja = [] # Iniciamos con una lista vacía

    # 2. Creación del formulario de registro
    with st.form("formulario_caja", clear_on_submit=True):
        col1, col2, col3 = st.columns(3)
        
        with col1:
            descripcion = st.text_input("Descripción de la transacción:")
        with col2:
            monto = st.number_input("Monto ($):", min_value=0.0, step=10.0, format="%.2f")
        with col3:
            tipo = st.selectbox("Tipo de movimiento:", ["Ingreso", "Gasto"])
            
        boton_registrar = st.form_submit_button("Registrar Transacción")
        
        # 3. Lógica al presionar el botón
        if boton_registrar:
            if descripcion.strip() == "" or monto <= 0:
                st.error("⚠️ Por favor, ingresa una descripción válida y un monto mayor a 0.")
            else:
                # Creación de un diccionario con los datos y lo agregamos a la lista
                nueva_transaccion = {
                    "Descripción": descripcion,
                    "Monto": monto,
                    "Tipo": tipo
                }
                st.session_state.historial_caja.append(nueva_transaccion)
                st.success("✅ Transacción registrada con éxito.")

    # 4. Cálculos utilizando bucles (List comprehensions de Python Fundamentals)
    total_ingresos = sum(item["Monto"] for item in st.session_state.historial_caja if item["Tipo"] == "Ingreso")
    total_gastos = sum(item["Monto"] for item in st.session_state.historial_caja if item["Tipo"] == "Gasto")
    saldo_final = total_ingresos - total_gastos

    # 5. Visualización del Resumen Financiero
    st.markdown("---")
    st.markdown(f"<h3 style='color: {color_naranja};'>Resumen Financiero</h3>", unsafe_allow_html=True)
    
    col_res1, col_res2, col_res3 = st.columns(3)
    col_res1.metric(label="Total Ingresos", value=f"${total_ingresos:,.2f}")
    col_res2.metric(label="Total Gastos", value=f"${total_gastos:,.2f}")
    col_res3.metric(label="Saldo Actual", value=f"${saldo_final:,.2f}")
    
    # Control de flujo para el mensaje de estado
    if saldo_final > 0:
        st.info("📈 El flujo de caja actual es **positivo** (A favor).")
    elif saldo_final < 0:
        st.warning("📉 El flujo de caja actual es **negativo** (En contra).")
    else:
        st.write("⚖️ El flujo de caja se encuentra en **cero**.")

    # 6. Mostrar el historial en una tabla
    if len(st.session_state.historial_caja) > 0:
        st.markdown(f"<h4 style='color: {color_gris};'>Historial de Movimientos</h4>", unsafe_allow_html=True)
        # Usamos st.table para mostrar la lista de diccionarios de forma limpia
        st.table(st.session_state.historial_caja)
        
        # Botón para limpiar el historial
        if st.button("Limpiar Historial"):
            st.session_state.historial_caja = []
            st.rerun() # Recarga la página para actualizar la vista

elif opcion == "Ejercicio 2: Registro NumPy":
    st.markdown(f"<h2 style='color: {color_verde};'>Ejercicio 2: Registro y Análisis con NumPy</h2>", unsafe_allow_html=True)
    st.write("Registra tus ventas, gestiona fechas y exporta los resultados para reportes regionales.")
    st.divider()
    
    # 1. Inicializar memoria temporal
    if "datos_numpy" not in st.session_state:
        st.session_state.datos_numpy = []

    # 2. Formulario de registro con FECHA
    with st.form("form_numpy", clear_on_submit=True):
        col_f1, col_f2 = st.columns(2)
        with col_f1:
            producto = st.text_input("Nombre del Producto:")
            # Selección de fecha: por defecto hoy, pero permite cambios manuales
            fecha_registro = st.date_input("Fecha de registro:", value=datetime.date.today())
        with col_f2:
            cantidad = st.number_input("Cantidad vendida:", min_value=1, step=1)
            precio = st.number_input("Precio unitario ($):", min_value=0.1, step=0.5, format="%.2f")
            
        btn_registro = st.form_submit_button("Añadir al registro")
        
        if btn_registro:
            if producto.strip() == "":
                st.error("⚠️ El nombre del producto es obligatorio.")
            else:
                # Guardamos los datos incluyendo la fecha (convertida a string para facilitar manejo)
                st.session_state.datos_numpy.append([producto, cantidad, precio, str(fecha_registro)])
                st.toast(f'¡{producto} registrado con éxito!', icon='✅')
                
    # 3. Procesamiento y Visualización
    if len(st.session_state.datos_numpy) > 0:
        # Extraemos datos numéricos para operaciones vectorizadas con NumPy
        cantidades = np.array([fila[1] for fila in st.session_state.datos_numpy])
        precios = np.array([fila[2] for fila in st.session_state.datos_numpy])
        totales = cantidades * precios
        
        # Construcción del DataFrame para visualización
        datos_completos = []
        for i in range(len(st.session_state.datos_numpy)):
            datos_completos.append({
                "Fecha": st.session_state.datos_numpy[i][3],
                "Producto": st.session_state.datos_numpy[i][0],
                "Cantidad": int(cantidades[i]),
                "Precio Unitario": float(precios[i]),
                "Total ($)": float(totales[i])
            })
            
        df_ventas = pd.DataFrame(datos_completos)
        
        st.markdown(f"<h3 style='color: {color_gris};'>Base de Datos de Operaciones</h3>", unsafe_allow_html=True)
        st.dataframe(df_ventas, use_container_width=True, hide_index=True)
        
        # 4. SECCIÓN DE EXPORTACIÓN (Funcional)
        st.divider()
        st.markdown(f"<h4 style='color: {color_verde};'>Exportar Datos</h4>", unsafe_allow_html=True)
        
        # Convertimos el DataFrame a CSV
        csv_data = df_ventas.to_csv(index=False).encode('utf-8')
        
        st.download_button(
            label="Descargar Reporte en CSV",
            data=csv_data,
            file_name=f"reporte_ventas_{datetime.date.today()}.csv",
            mime="text/csv",
        )

        # 5. Dashboard de Resultados
        st.divider()
        st.markdown(f"<h3 style='color: {color_naranja};'>Resumen de Gestión</h3>", unsafe_allow_html=True)
        col_m1, col_m2, col_m3 = st.columns(3)
        
        total_ventas = np.sum(totales)
        promedio_ventas = np.mean(totales)
        producto_top = df_ventas.loc[df_ventas["Cantidad"].idxmax(), "Producto"]
        
        col_m1.metric("Ingreso Acumulado", f"${total_ventas:,.2f}")
        col_m2.metric("Venta Promedio", f"${promedio_ventas:,.2f}")
        col_m3.metric("Producto Más Vendido", producto_top)
        
        if st.button("Reiniciar Registro", key="reset_np"):
            st.session_state.datos_numpy = []
            st.rerun()
    else:
        st.info("ℹ️ Completa el formulario para visualizar el análisis y las opciones de descarga.")
elif opcion == "Ejercicio 3: Funciones":
    st.markdown(f"<h2 style='color: {color_verde};'>Ejercicio 3: Integración de Funciones y Visualización</h2>", unsafe_allow_html=True)
    st.write("Analiza resultados de salud y productividad con gráficos dinámicos.")
    st.divider()

    if "historial_funciones" not in st.session_state:
        st.session_state.historial_funciones = []

    tab1, tab2 = st.tabs(["🩺 Calculadora de Salud (IMC)", "🏭 Productividad Laboral"])

    with tab1:
        st.markdown(f"<h4 style='color: {color_naranja};'>Cálculo de Índice de Masa Corporal</h4>", unsafe_allow_html=True)
        with st.form("form_imc", clear_on_submit=False):
            col1, col2 = st.columns(2)
            with col1:
                peso = st.number_input("Peso (kg):", min_value=1.0, step=0.5, format="%.2f", key="p_imc")
            with col2:
                altura = st.number_input("Altura (metros):", min_value=0.5, max_value=2.5, step=0.01, format="%.2f", key="a_imc")
            btn_imc = st.form_submit_button("Calcular IMC")
            
            if btn_imc:
                try:
                    res = lf.calcular_imc(peso, altura)
                    st.success(f"Clasificación: **{res['clasificacion']}**")
                    st.session_state.historial_funciones.append({
                        "Fecha": datetime.datetime.now().strftime("%H:%M:%S"),
                        "Módulo": "Salud (IMC)",
                        "Valor": round(res['imc'], 2),
                        "Detalle": f"IMC: {res['imc']:.2f} ({res['clasificacion']})"
                    })
                except Exception as e:
                    st.error(f"Error: {e}")

    with tab2:
        st.markdown(f"<h4 style='color: {color_naranja};'>Métricas de Productividad Operativa</h4>", unsafe_allow_html=True)
        with st.form("form_prod", clear_on_submit=False):
            col_p1, col_p2, col_p3 = st.columns(3)
            with col_p1: unds = st.number_input("Unidades:", min_value=1.0, key="u_prod")
            with col_p2: hrs = st.number_input("Horas:", min_value=1.0, key="h_prod")
            with col_p3: trab = st.number_input("Trabajadores:", min_value=1, key="t_prod")
            btn_prod = st.form_submit_button("Calcular Productividad")
            
            if btn_prod:
                try:
                    res = lf.calcular_productividad_laboral(unds, hrs, trab)
                    st.metric("Prod. por Hora", f"{res['productividad_por_hora']} unds")
                    st.session_state.historial_funciones.append({
                        "Fecha": datetime.datetime.now().strftime("%H:%M:%S"),
                        "Módulo": "Productividad",
                        "Valor": res['productividad_por_hora'],
                        "Detalle": f"{res['productividad_por_hora']} unidades/hora"
                    })
                except Exception as e:
                    st.error(f"Error: {e}")

    # --- SECCIÓN DE GRÁFICOS PROFESIONALES ---
    if len(st.session_state.historial_funciones) > 0:
        st.divider()
        df_func = pd.DataFrame(st.session_state.historial_funciones)
        
        st.markdown(f"<h3 style='color: {color_gris}; text-align: center;'>Análisis Visual de Consultas</h3>", unsafe_allow_html=True)
        
        col_graf1, col_graf2 = st.columns(2)
        
        with col_graf1:
            # 1. Gráfico de Barras: Frecuencia por Módulo
            fig_bar = px.bar(
                df_func['Módulo'].value_counts().reset_index(), 
                x='Módulo', 
                y='count',
                title="<b>Distribución de Consultas</b>",
                labels={'Módulo': 'Categoría', 'count': 'Cantidad'},
                color='Módulo',
                color_discrete_map={"Salud (IMC)": color_verde, "Productividad": color_naranja}
            )
            fig_bar.update_layout(showlegend=False, title_x=0.5)
            st.plotly_chart(fig_bar, use_container_width=True)

        with col_graf2:
            # 2. Gráfico de Líneas: Evolución de los Valores
            fig_line = px.line(
                df_func, 
                x='Fecha', 
                y='Valor',
                title="<b>Tendencia de Resultados</b>",
                labels={'Valor': 'Resultado Numérico', 'Fecha': 'Hora de Registro'},
                markers=True,
                line_shape="linear"
            )
            fig_line.update_traces(line_color=color_gris, marker=dict(size=10, color=color_naranja))
            fig_line.update_layout(title_x=0.5)
            st.plotly_chart(fig_line, use_container_width=True)

        # Mostrar tabla de historial debajo
        with st.expander("Ver detalle del historial de datos"):
            st.dataframe(df_func[['Fecha', 'Módulo', 'Detalle']], use_container_width=True, hide_index=True)
            if st.button("Limpiar todo el historial"):
                st.session_state.historial_funciones = []
                st.rerun()
    else:
        st.info("ℹ️ Realiza algunos cálculos arriba para generar las gráficas automáticas.")

elif opcion == "Ejercicio 4: Clases y CRUD":
    st.markdown(f"<h2 style='color: {color_verde};'>Ejercicio 4: Sistema CRUD (Gestión de Personal)</h2>", unsafe_allow_html=True)
    st.write("Sistema de administración de nómina utilizando Programación Orientada a Objetos (POO).")
    st.divider()

    # 1. Inicializar la "Base de Datos" temporal en memoria
    if "db_empleados" not in st.session_state:
        st.session_state.db_empleados = []

    # 2. Navegación del CRUD con TABS
    tab_crear, tab_leer, tab_gestionar = st.tabs(["➕ Registrar Empleado", "📋 Directorio y Nómina", "⚙️ Gestionar (Editar/Eliminar)"])

    # --- CREATE (Crear) ---
    with tab_crear:
        st.markdown(f"<h4 style='color: {color_naranja};'>Alta de Nuevo Empleado</h4>", unsafe_allow_html=True)
        with st.form("form_crear_emp", clear_on_submit=True):
            col1, col2 = st.columns(2)
            with col1:
                nombre = st.text_input("Nombre Completo:")
                salario = st.number_input("Salario Base ($):", min_value=1.0, step=100.0)
            with col2:
                # Validamos porcentajes entre 0 y 100 tal como lo exige tu librería
                p_bono = st.number_input("Bono (%):", min_value=0.0, max_value=100.0, step=1.0)
                p_desc = st.number_input("Descuento (%):", min_value=0.0, max_value=100.0, step=1.0)

            btn_crear = st.form_submit_button("Registrar Empleado")
            
            if btn_crear:
                try:
                    # Instanciamos la clase Empleado
                    nuevo_emp = lc.Empleado(nombre, salario, p_bono, p_desc)
                    
                    # Guardamos los datos puros y el resumen calculado en la sesión
                    st.session_state.db_empleados.append({
                        "nombre": nombre,
                        "salario_base": salario,
                        "porcentaje_bono": p_bono,
                        "porcentaje_descuento": p_desc,
                        "resumen": nuevo_emp.resumen()
                    })
                    st.toast(f"✅ Empleado {nombre} registrado exitosamente.")
                except Exception as e:
                    st.error(f"⚠️ Error al crear: {e}")

    # --- READ (Leer) ---
    with tab_leer:
        if len(st.session_state.db_empleados) > 0:
            st.markdown(f"<h4 style='color: {color_gris};'>Directorio Activo</h4>", unsafe_allow_html=True)
            
            # Extraemos únicamente el diccionario "resumen" de cada empleado para la tabla
            datos_mostrar = [emp["resumen"] for emp in st.session_state.db_empleados]
            df_emp = pd.DataFrame(datos_mostrar)
            
            # Renombramos columnas para mejor presentación visual
            df_emp.columns = ["Nombre", "Salario Base", "Bono", "Descuento", "Salario Neto"]
            
            # Formateamos los números a formato moneda en el DataFrame
            for col in ["Salario Base", "Bono", "Descuento", "Salario Neto"]:
                df_emp[col] = df_emp[col].apply(lambda x: f"${x:,.2f}")

            st.dataframe(df_emp, use_container_width=True, hide_index=True)

            # KPIs Generales
            st.divider()
            total_nomina = sum(emp["resumen"]["salario_neto"] for emp in st.session_state.db_empleados)
            promedio_nomina = total_nomina / len(st.session_state.db_empleados)

            col_m1, col_m2 = st.columns(2)
            col_m1.metric("Total Nómina a Pagar", f"${total_nomina:,.2f}")
            col_m2.metric("Salario Neto Promedio", f"${promedio_nomina:,.2f}")
        else:
            st.info("ℹ️ El directorio está vacío. Ve a la pestaña 'Registrar Empleado' para comenzar.")

    # --- UPDATE / DELETE (Actualizar y Eliminar) ---
    with tab_gestionar:
        if len(st.session_state.db_empleados) > 0:
            st.markdown(f"<h4 style='color: {color_naranja};'>Actualización de Datos</h4>", unsafe_allow_html=True)
            
            # Buscador/Selector de empleado
            nombres = [emp["nombre"] for emp in st.session_state.db_empleados]
            seleccion = st.selectbox("Seleccione un empleado a modificar:", nombres)
            
            # Obtenemos el índice del empleado seleccionado
            idx = nombres.index(seleccion)
            emp_actual = st.session_state.db_empleados[idx]

            # Formulario pre-llenado con los datos actuales
            with st.form("form_editar_emp"):
                col_e1, col_e2 = st.columns(2)
                with col_e1:
                    nuevo_nombre = st.text_input("Nombre", value=emp_actual["nombre"])
                    nuevo_salario = st.number_input("Salario Base ($)", min_value=1.0, value=float(emp_actual["salario_base"]))
                with col_e2:
                    nuevo_p_bono = st.number_input("Bono (%)", min_value=0.0, max_value=100.0, value=float(emp_actual["porcentaje_bono"]))
                    nuevo_p_desc = st.number_input("Descuento (%)", min_value=0.0, max_value=100.0, value=float(emp_actual["porcentaje_descuento"]))

                btn_actualizar = st.form_submit_button("Actualizar Datos")

            # Botón de eliminar (fuera del formulario para evitar recargas accidentales)
            st.write("")
            btn_eliminar = st.button("❌ Eliminar Registro", type="primary", use_container_width=True)

            # Lógica de Actualización (Update)
            if btn_actualizar:
                try:
                    # Instanciamos la clase nuevamente para recalcular todo con los nuevos datos
                    emp_modificado = lc.Empleado(nuevo_nombre, nuevo_salario, nuevo_p_bono, nuevo_p_desc)
                    
                    # Sobrescribimos el registro en el índice específico
                    st.session_state.db_empleados[idx] = {
                        "nombre": nuevo_nombre,
                        "salario_base": nuevo_salario,
                        "porcentaje_bono": nuevo_p_bono,
                        "porcentaje_descuento": nuevo_p_desc,
                        "resumen": emp_modificado.resumen()
                    }
                    st.success("✅ Datos actualizados correctamente.")
                    st.rerun() # Recarga para mostrar cambios
                except Exception as e:
                    st.error(f"⚠️ Error al actualizar: {e}")

            # Lógica de Eliminación (Delete)
            if btn_eliminar:
                st.session_state.db_empleados.pop(idx)
                st.warning("🗑️ Empleado eliminado del sistema.")
                st.rerun()
        else:
            st.info("ℹ️ No hay empleados disponibles para gestionar.")

