import streamlit as st
from datetime import datetime, time, timedelta, date

st.set_page_config(
    page_title ="Autocine y de eventos", 
    page_icon="🎃🎬", 
    layout = "centered")

st.title("Autocine y Gestion de eventos🎬")

st.markdown("hola bienvenido a tu sistema creado por Gabriela para ayudarte a gestionar eventos")

def crear_eventos(name, fecha, hora_inicio, hora_fin,):
    inicio = datetime.combine(fecha, hora_inicio)
    fin = datetime.combine(fecha, hora_fin)
    duracion = fin - inicio 

    if inicio>fin:
        st.error("El horario de inicio tiene que ser menor que el del fin")
    elif duracion > timedelta(hours = 4):
        st.error("el evento debe durar maximo 4 horas")
    else:
        st.success("Evento guardado correctamente")

menu = st.sidebar.selectbox("Menu",
                            ["Crear eventos", "Lista de eventos", "Recursos que disponemos"]
                            )
if menu == "Crear eventos":
    st.header("Crear eventos")
    st.subheader("Escriba, porfavor los datos de su eventos")
    name = st.text_input("nombre:")
    fecha = st.date_input("dia")
    hora_inicio = st.time_input("inicio")
    hora_fin = st.time_input("fin")
   
    if st.button("Guardar evento"):
        crear_eventos(name, fecha, hora_inicio, hora_fin,)


