import streamlit as st
from datetime import datetime, date, time, timedelta
import json
import funciones_restricciones

class Empresa:
    def __init__(self,name_empresa,Id_empresa,recursos_empresa,personal_empresa):
        self.name_empresa = name_empresa
        self.Id_empresa = Id_empresa
        self.recursos_empresa = recursos_empresa
        self.personal_empresa = personal_empresa
    
    def convertir(self):
       return {
          "name empresa" : self.name_empresa,
          "Id empresa" : self.Id_empresa,
          "recursos empresa" : self.recursos_empresa,
          "personal empresa" : self.personal_empresa
       }

    def guardar_empresa(name_empresa,Id_empresa,recursos_empresa,personal_empresa):
    
        if not name_empresa:
            st.error("Escriba el nombre de la empresa")
        elif not Id_empresa:
            st.error("Id es obligatorio")
        elif not recursos_empresa:
            st.error("Escriba los recursos de la empresa")
        elif not personal_empresa:
            st.error("Escribe el personal de la empresa")
        
        if  funciones_restricciones.restricciones_empresa(recursos_empresa,personal_empresa):    
            nueva_empresa = Empresa(name_empresa,Id_empresa,recursos_empresa,personal_empresa)
            try:
                with open("data/Empresas.JSON", "r") as archivo:
                    jsoncargado = json.load(archivo) 
            except:
                jsoncargado = {"Empresas":[]}
        
            
            jsoncargado["Empresas"].append(nueva_empresa.convertir())
            with open("data/Empresas.JSON","w") as archivo:
                json.dump(jsoncargado,archivo,indent=4)
            st.success("Evento guardado correctamente")
      



        


