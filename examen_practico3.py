import streamlit as st
import numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageFont
import pandas as pd
import mimetypes
import io

st.set_page_config(page_title='Proyecto Práctico - ID-Gen PRO')

with st.sidebar:
    st.header(':material/settings: Configuración')
    with st.form('Formulario Datos'):
        nombre = st.text_input('Nombre Completo',value='SANDRA SANCHEZ', key='nombre')
        cargo = st.text_input('Cargo',value='Coordinador',key='cargo')
        num_empleado = st.text_input('Número de Empleado',value='EMP-0001',key = 'num')

        if ((not nombre) & (not cargo) & (not num_empleado)):
            st.info('Registrar datos en el formulario')
        else:
            st.success('Datos registrados correctamente')
        cargar_datos = st.form_submit_button('Cargar Datos')
        

    st.header(':material/palette: Estética')
    color = st.color_picker('Elija un color', '#0022ff') 

    st.header(':material/photo_camera: Multimedia')
    imagen = st.file_uploader('Subir foto de perfil', type =['jpg','png','jpeg'], key='foto')
    


st.title(':material/id_card: ID-Gen Pro',text_alignment='center')
st.markdown(
    "<p style='text-align: center; font-size: 24px;'><span style='font-weight:bold;'>Proyecto Final</span>: Generador de Identidad Corporativa</p>",
    unsafe_allow_html=True
)
st.write('---')

def creacion_carnet(imagen, nombre, cargo, num_empleado, color):
   
    ancho = 400
    alto = 600
    carnet = Image.new('RGB', (ancho, alto), 'white')
    draw = ImageDraw.Draw(carnet)
    color_rgb = tuple(int(color[i:i+2], 16) for i in (1, 3, 5))
    draw.rectangle([(0,0),(ancho,200)], fill=color_rgb)


    foto = Image.open(imagen).convert('RGB')
    foto = foto.resize((160,160))
    mask = Image.new("L", (160,160),0)
    draw_mask = ImageDraw.Draw(mask)
    draw_mask.ellipse((0,0,160,160), fill=255)
    foto_circular = Image.new('RGBA',(160,160))
    foto_circular.paste(foto,(0,0),mask=mask)
    pos_x = int((ancho/2) - 80)
    pos_y = 120
    carnet.paste(foto_circular,(pos_x,pos_y),mask)

    try:
        font_nombre = ImageFont.truetype('arial.ttf',28)
        font_info = ImageFont.truetype('arial.ttf',22)
        font_gris = ImageFont.truetype('arial.ttf',18)
    except:
        font_nombre = ImageFont.load_default()
        font_info = ImageFont.load_default()
        font_gris = ImageFont.load_default()

    bbox_n = draw.textbbox((0,0), nombre, font=font_nombre)  
    ancho_texto_n = bbox_n[2] - bbox_n[0]
    x_texto_n = (ancho - ancho_texto_n) / 2
    draw.text((x_texto_n,300), nombre, fill='black', font=font_nombre)
    draw.text((ancho/2 - 60,340), cargo, fill='black', font=font_info)
    draw.text((ancho/2 - 80,380), '---------------------', fill=color, font=font_info)
    draw.text((ancho/2 - 120,420), 'EMPLEADO ID ' + num_empleado, fill='black', font=font_info)

    color_gris_claro = (230,230,230)
    draw.rectangle([(0,520),(ancho,600)], fill=color_gris_claro)
    draw.text((ancho/2 - 170,550), 'PROPIEDAD PRIVADA - USO INTERNO', fill='grey', font=font_gris)

    return carnet

def limpiar_datos():
    st.session_state['nombre'] = ''
    st.session_state['cargo'] = ''
    st.session_state['num'] = ''
    st.session_state['foto'] = None


c1,c2 = st.columns(2)

imagen_generada = None

with c1:
    st.header('Vista Previa',text_alignment='center')
    if imagen is not None:
        imagen_generada = creacion_carnet(imagen, nombre, cargo, num_empleado, color)
        st.image(imagen_generada,caption='Carnet Generado',use_container_width=True)
    else:
        st.info('Sube una foto para generar el carnet')

with c2:
    st.header('Exportar',text_alignment='center')
    st.write('Verifica que los datos sean correctos. La imagen se descargará en formato PNG de alta resolución')
    
    if imagen_generada is not None:
        buffer = io.BytesIO()
        imagen_generada.save(buffer, format = 'PNG')

        st.download_button(
            label=':material/download: Descargar Credencial',
            data = buffer.getvalue(),
            use_container_width=True,
            type='primary',
            file_name = f'Carnet_Generado_{nombre}.png',
            mime = 'image/png'
        )
    if st.button(':material/star: Limpiar Todo', use_container_width=True):
        st.rerun()
