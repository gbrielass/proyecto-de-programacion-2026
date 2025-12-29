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


    def crear_eventos(name,Id,name_event,event,fecha,hora_inicio,hora_fin,recursos,personal,):
        
        inicio = datetime.combine(fecha, hora_inicio)
        fin = datetime.combine(fecha, hora_fin)
        duracion = fin - inicio 
        
        if not name:
            st.error("Escriba su nombre")
        elif not Id:
           st.error("El ID es obligatorio")
        elif len(Id) != 8:
           st.error("El ID debe tener 8 digitos")
        elif Id.isdigit() == False:
           st.error("El ID son solo numeros")
        elif not name_event:
            st.error("Escriba el nombre de su evento")
        elif not recursos:
           st.error("Escriba los recursos")
        elif not fecha:
           st.error("Escriba la fecha")
        elif duracion > timedelta(hours = 12):
          st.error("el evento debe durar maximo 12 horas")
        elif hora_inicio == hora_fin:
           st.error("Escriba correctamente la hora")
        else:
          fecha_str = fecha.isoformat()
          nuevo_cliente = {
             "nombre":name,
             "ID":Id,
             "Nombre del evento":name_event,
             "Tipo de evento":event,
             "fecha":fecha_str,
             "hora de inicio": inicio.isoformat(),
             "hora de fin": fin.isoformat(),
             "recursos a necesitar":recursos,
             "personal a necesitar":personal
            }
          try:
             with open("data/clientes.JSON", "r") as archivo:
                jsoncargado = json.load(archivo)
             
          except:
             jsoncargado = {"Eventos":[]}
            
         
          jsoncargado["Eventos"].append(nuevo_cliente)
          
         
          with open("data/clientes.JSON","w") as archivo:
             json.dump(jsoncargado,archivo,indent=4)
          st.success("Evento guardado correctamente")


