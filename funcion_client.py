import streamlit as st
from datetime import datetime, date, time, timedelta
import json
import funciones_restricciones

class Evento:
   def __init__(self,name,Id,name_event,event,fecha,hora_inicio,hora_fin,recursos,personal, empresa_id):
        self.name = name
        self.Id = Id
        self.name_event = name_event
        self.event = event
        self.fecha = fecha
        self.hora_inicio = hora_inicio
        self.hora_fin = hora_fin
        self.recursos = recursos
        self.personal = personal
        self.empresa_id = empresa_id

   def convertir(self):
       return {
          "name": self.name,
          "Id": self.Id,
          "name_event": self.name_event,
          "event":self.event,
          "fecha":str(self.fecha),
          "hora_inicio":str(self.hora_inicio),
          "hora_fin":str(self.hora_fin),
          "recursos":self.recursos,
          "personal":self.personal,
          "empresa_id": self.empresa_id
       }
   with open("data/Empresas.JSON") as archivo:
      ceo = json.load(archivo)
   
   with open ("data/clientes.JSON") as archivo:
      client = json.load(archivo)

   def find_empresa(recursos, personal, ceo):
      empresas_validas = []

      for empresa in ceo["Empresas"]:
         id_empresa = empresa["Id empresa"]
         recursos_empresa = empresa["recursos empresa"]
         personal_empresa = empresa["personal empresa"]

         cumple_recursos = True
         for r in recursos:
            encontrado = False 

            for r_emp in recursos_empresa:
               if r == r_emp:
                  encontrado = True
                  break

            if encontrado == False:
               cumple_recursos = False
               break

         if cumple_recursos == False:
            continue

         cumple_personal = True

         for p in personal:

            encontrado = False
            for p_emp in personal_empresa:
               if p == p_emp:
                  encontrado = True
                  break

            if encontrado == False:
               cumple_personal = False 
               break

         if cumple_personal == True:
            empresas_validas.append(id_empresa)

      return empresas_validas
                                  
   def find_time(empresa_id, fecha, hora_inicio, hora_fin, recursos, personal, client):
      
      hi = datetime.strptime(str(hora_inicio), "%H:%M:%S")
      hf =  datetime.strptime(str(hora_fin), "%H:%M:%S")

      for c in client["Eventos"]:
       if c["empresa_id"] == empresa_id:
          if c["fecha"] == str(fecha):
               ci = datetime.strptime(c["hora_inicio"], "%H:%M:%S")
               cf = datetime.strptime(c["hora_fin"], "%H:%M:%S")

               if hi < cf and hf > ci:
                  
                  for r1 in recursos :
                     for r2 in c["recursos"]:
                        if r1 == r2:
                           return False
                  
                  for p1 in personal:
                     for p2 in c["personal"]:
                        if p1 == p2:
                           return False
      return True
   
   def seeker(empresas_validas, fecha, hora_inicio, hora_fin, recursos, personal, client):
      for i in range(len(empresas_validas)):
         if Evento.find_time(empresas_validas[i],fecha, hora_inicio, hora_fin, recursos, personal, client):
            return empresas_validas[i]
      return "no hay"

   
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
        elif funciones_restricciones.restricciones_clientes(recursos,personal):
            with open("data/Empresas.JSON") as archivo:
               ceo = json.load(archivo)
   
            with open ("data/clientes.JSON") as archivo:
               client = json.load(archivo)
               lista_temporal = Evento.find_empresa(recursos, personal, ceo)
               if lista_temporal == []:
                     st.error("No disponemos de lo que necsita")
               else:
                     if Evento.seeker(lista_temporal, fecha, hora_inicio, hora_fin, recursos, personal, client) == "no hay":
                        st.error("En ese horario no se puede realizar")
                     else:
                        id_empresa = Evento.seeker(lista_temporal, fecha, hora_inicio, hora_fin, recursos, personal, client)
   
                        nuevo_cliente = Evento(name,Id,name_event,event,fecha,hora_inicio,hora_fin,recursos,personal,id_empresa)
                        try:
                           with open("data/clientes.JSON", "r") as archivo:
                              jsoncargado = json.load(archivo)
                           
                        except:
                           jsoncargado = {"Eventos":[]}
                           
                        jsoncargado["Eventos"].append(nuevo_cliente.convertir())
                        
                        with open("data/clientes.JSON","w") as archivo:
                           json.dump(jsoncargado,archivo,indent=4)
                        st.success("Evento guardado correctamente")


