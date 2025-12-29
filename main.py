import streamlit as st
from datetime import datetime, time, timedelta, date
from funcion_client import Evento
import json

#Presentacion de la app
st.set_page_config(
    page_title ="Eventos", 
    page_icon="🎃🎬", 
    layout = "centered")

st.title("Gbrielas𝜗ৎ eventos𐃯")
st.subheader("Seguridad y organizacion en sus eventos ")

st.sidebar.title("Usuario")
menu = st.sidebar.selectbox("",("Empresa","Cliente","Eventos del dia","Eliminar algun evento"))


if menu == "Cliente":
    name = st.text_input("Nombre:")
    Id = st.text_input("ID:")
    name_event = st.text_input("Nombre del evento:")
    event = st.selectbox("Que tipo de evento hara",("Boda","Feria","Gala","Fiesta","Karaoke","Baby Shower","Graduacion"))
    fecha = st.date_input("Escriba fecha de su evento")
    hora_inicio = st.time_input("Hora de inicio:")
    hora_fin = st.time_input("Hora de fin:")
    recursos = st.multiselect("Recursos a necesitar:",("Mesas y sillas","Escenario","Altar","alfombra","iluminacion ambiental","Musica en vivo","Bocinas","Carpas","Stand de comida","Globos","proyector","microfonos","Luz de escenario",))
    personal = st.multiselect("Personal a necesitar:",("tecnico de proyeccion","tecnico de sonido","Tecnico de iluminacion","Banda","cantante","DJ","encargado del stand","meseros"))



    if st.button("Guardar evento"):
      Evento.crear_eventos(name,Id,name_event,event,fecha,hora_inicio,hora_fin,recursos,personal,)
elif menu == "Eliminar":
   option = st.selectbox("Que desea eliminar:","Empresa","Evento")
   if option == "Empresa":
      st.write("Rellene estas cosas para eliminar su empresa")
      name_delete = st.text_input("Escriba nombre de su empresa:")
      name_id = st.text_input("Escriba ID de su empresa")
         