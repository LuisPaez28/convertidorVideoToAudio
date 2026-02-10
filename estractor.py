import streamlit as st
from moviepy import VideoFileClip
import tempfile
import os

# Configuración de la página
st.set_page_config(page_title="Audio Extractor Pro", page_icon="🎵")

st.title("🎵 Extractor de Audio Web")
st.write("Sube tu video y obtén el audio en **MP3 de Alta Calidad (320kbps)**.")

# 1. Widget de subida de archivo
uploaded_file = st.file_uploader("Arrastra tu video aquí", type=["mp4", "mkv", "avi", "mov", "webm"])

if uploaded_file is not None:
    # Información del archivo
    st.video(uploaded_file)
    st.info(f"Archivo cargado: {uploaded_file.name}")

    # Botón para iniciar la magia
    if st.button("🚀 Extraer Audio"):
        try:
            with st.spinner("Procesando... esto puede tardar unos segundos..."):
                
                # --- TRUCO TÉCNICO ---
                # Guardamos el archivo de memoria a un temporal en disco
                # para que MoviePy pueda leerlo.
                tfile = tempfile.NamedTemporaryFile(delete=False) 
                tfile.write(uploaded_file.read())
                
                # Preparamos el nombre de salida
                base_name = os.path.splitext(uploaded_file.name)[0]
                audio_filename = f"{base_name}.mp3"
                
                # Cargamos el clip
                clip = VideoFileClip(tfile.name)
                
                # Procesamos el audio
                # IMPORTANTE: logger=None para evitar conflictos con MoviePy 2.0
                clip.audio.write_audiofile(audio_filename, bitrate="320k", logger=None)
                
                clip.close() # Liberamos el video
                tfile.close() # Cerramos el temporal

            # --- ZONA DE ÉXITO ---
            st.success("¡Conversión completada!")
            
            # Leemos el archivo MP3 generado para permitir la descarga
            with open(audio_filename, "rb") as f:
                audio_bytes = f.read()
                
            st.download_button(
                label="⬇️ Descargar MP3",
                data=audio_bytes,
                file_name=audio_filename,
                mime="audio/mpeg"
            )

            # Limpieza: Borramos los archivos temporales para no llenar el servidor
            os.remove(tfile.name)
            os.remove(audio_filename)

        except Exception as e:
            st.error(f"Ocurrió un error: {e}")

# Footer estético
st.markdown("---")
st.markdown("Creado con Python 🐍 y Streamlit")