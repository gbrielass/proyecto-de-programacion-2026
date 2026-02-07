import streamlit as st
from datetime import datetime, date, time, timedelta
import json

def remove_any(option, name_Id):
    if not name_Id:
        st.error("El id es obligatorio")
    else:
        if option == "Empresa":
            with open("data/Empresas.JSON") as archivo:
                ceo = json.load(archivo)
            encontrado = False
        
            for empresa in ceo["Empresas"][:]:
                if str(name_Id) == str(empresa["Id empresa"]):
                    ceo["Empresas"].remove(empresa)
                    encontrado = True
                    break
            if encontrado == True:
                with open("data/Empresas.JSON", "w") as archivo:
                    json.dump(ceo, archivo, indent = 4)
                st.success("Empresa eliminada con éxito")
            else:
                st.error("Asegurese de que este correctamente escrito su Id")

        elif option == "Evento":
            with open("data/clientes.JSON") as archivo:
                client = json.load(archivo)
            encontrado = False

            for cliente in client["Eventos"][:]:
                if str(name_Id) == str(cliente["Id"]):
                    client["Eventos"].remove(cliente)
                    encontrado = True
                    break
            if encontrado == True:
                with open("data/clientes.JSON", "w") as archivo:
                    json.dump(client, archivo, indent=4)
                st.success("Evento eliminado con exito")
            else:
                st.error("Asegurese de escribir correctamente su Id")