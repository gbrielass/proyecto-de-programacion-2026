import streamlit as st
from datetime import datetime, date, time, timedelta
import json

class Evento:
    def __init__(self,name,event,name_event,recursos,fecha,hora_inicio,hora_fin):
        self.name = name
        self.event = event
        self.name_event = name_event
        self.fecha = fecha
        self.hora_inicio = hora_inicio
        self.hora_fin = hora_fin
        self.recursos = recursos


    def crear_eventos(name,event,name_event,recursos,fecha,hora_inicio,hora_fin):
        
        inicio = datetime.combine(fecha, hora_inicio)
        fin = datetime.combine(fecha, hora_fin)
        duracion = fin - inicio 
        
        if not name:
            st.error("Escriba su nombre")
        elif not name_event:
            st.error("Escriba el nombre de su evento")
        elif not recursos:
           st.error("Escriba los recursos")
        elif not "," in recursos:
           st.warning("asegurese de escribir bien las comas")
        elif not fecha:
           st.error("Escriba la fecha")
        elif inicio>fin:
          st.error("El horario de inicio tiene que ser menor que el del fin")
        elif duracion > timedelta(hours = 12):
          st.error("el evento debe durar maximo 12 horas")
        elif hora_inicio == hora_fin:
           st.error("Escriba correctamente la hora")
        else:
          st.success("Evento guardado correctamente")


