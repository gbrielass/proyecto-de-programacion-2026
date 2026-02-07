import streamlit as st
from datetime import datetime, date, time, timedelta
import json

def restricciones_empresa(recursos_empresa,personal_empresa):
    
    if "Escenario" in recursos_empresa and "Luz de escenario" not in recursos_empresa:
        st.error("Si dispone un escenario tiene que tener una luz de escenario")
    elif "Proyector" in recursos_empresa and "Tecnico de proyeccion" not in personal_empresa:
        st.error("Si dispone un Proyector tiene que tener una Tecnico de proyeccion")
    elif "Bocinas" in recursos_empresa and "Tecnico de sonido" not in personal_empresa:
        st.error("Si dispone Bocinas tiene que tener un Tecnico de sonido")
    elif "Stand de comida" in recursos_empresa and "Encargado del stand" not in personal_empresa:
        st.error("Si dispone un Stand de comida tiene que tener un Encargado del stand")
    elif "Luz escenario" in recursos_empresa and "Tecnico de iluminacion" not in personal_empresa:
        st.error("Si dispone Luz de escenario tiene que tener un tecnico de iluminacion")
    elif "Iluminacion ambiental" in recursos_empresa and "Tecnico de iluminacion" not in personal_empresa:
        st.error("Si dispone iluminacion ambiental tiene que tener un tecnico de iluminacion")
    elif "Alfombra" and "Carpas" in recursos_empresa:
        st.error("No puedes disponer Alfombras y Carpas en tu inventario por seguridad y estetica")
    elif "Altar" and "Carpas" in recursos_empresa :
        st.error("No puedes disponer Alfombras y Carpas en tu inventario por seguridad y estetica")
    elif "Fuegos artificiales" in recursos_empresa and "Iluminacion ambiental" not in recursos_empresa:
        st.error("Si dispone fuegos artificiales tiene que tener iluminacion ambiental")
    elif ("cantante" or "Banda") in personal_empresa and "microfonos" not in recursos_empresa:
        st.error("Si dispone de algun servicio musical debe contar con un microfonos")
    else:
        return True
    return False

    
def restricciones_clientes(recursos,personal):
    
    if "Escenario" in recursos and "Luz de escenario" not in recursos:
        st.error("Si desea un escenario tiene que tener una luz de escenario")
    elif "Proyector" in recursos and "Tecnico de proyeccion" not in personal:
        st.error("Si desea un Proyector tiene que tener una Tecnico de proyeccion")
    elif "Bocinas" in recursos and "Tecnico de sonido" not in personal:
        st.error("Si desea Bocinas tiene que tener un Tecnico de sonido")
    elif "Stand de comida" in recursos and "Encargado del stand" not in personal:
        st.error("Si desea un Stand de comida tiene que tener un Encargado del stand")
    elif "Luz escenario" in recursos and "Tecnico de iluminacion" not in personal:
        st.error("Si desea Luz de escenario tiene que tener un tecnico de iluminacion")
    elif "Iluminacion ambiental" in recursos and "Tecnico de iluminacion" not in personal:
        st.error("Si desea iluminacion ambiental tiene que tener un tecnico de iluminacion")
    elif "Alfombra" and "Carpas" in recursos:
        st.error("No puedes desea Alfombras y Carpas en tu inventario por seguridad y estetica")
    elif "Altar" and "Carpas" in recursos :
        st.error("No puedes desea Alfombras y Carpas en tu inventario por seguridad y estetica")
    elif "Fuegos artificiales" in recursos and "Iluminacion ambiental" not in recursos:
        st.error("Si desea fuegos artificiales tiene que tener iluminacion ambiental")
    elif ("cantante" or "Banda") in personal and "microfonos" not in recursos:
        st.error("Si desea de algun servicio musical debe contar con un microfonos")
    else:
        return True
    return False
