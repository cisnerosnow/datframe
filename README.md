# datframe - Frame Extractor

**Made by @cisnerosnow**

Una aplicación GUI profesional para extraer frames de videos en cualquier momento específico.

---

## Características

- **Interfaz gráfica moderna y elegante** con diseño oscuro
- **Preview del video en tiempo real** con reproducción
- **Barra deslizadora** para navegar por el video frame por frame
- **Botón de play/pause** para reproducción del video
- **Información detallada**: tiempo actual, frames, duración total
- **Extracción de frames** en formato PNG o JPG
- **Soporte múltiples formatos**: MP4, AVI, MOV, MKV, FLV, WMV

---

## Instalación y Compilación

### Opción 1: Ejecutar desde Python

1. Instala las dependencias:
```bash
pip install -r requirements.txt
```

2. Ejecuta la aplicación:
```bash
python datframe.py
```

### Opción 2: Compilar a .exe

1. Ejecuta el script de compilación:
```bash
build_exe.bat
```

2. El archivo `datframe.exe` estará en la carpeta `dist/`

3. Puedes copiar `datframe.exe` a cualquier ubicación y ejecutarlo sin necesidad de Python

---

## Cómo usar

### 1. Seleccionar un video

- Haz clic en el botón **"📁 Seleccionar Video"**
- Navega hasta tu video y selecciónalo
- El video se cargará y mostrará el primer frame

### 2. Navegar por el video

**Usando el slider:**
- Arrastra la barra deslizadora para moverte por el video
- Puedes ir frame por frame o saltar a cualquier momento

**Usando el botón de play:**
- Haz clic en **▶** para reproducir el video
- Haz clic en **⏸** para pausar
- La barra se moverá automáticamente mientras se reproduce

### 3. Extraer un frame

1. Navega hasta el momento exacto que deseas capturar
2. Haz clic en **"💾 Extraer Frame"**
3. Elige dónde guardar el archivo
4. El frame se guardará en alta calidad

---

## Información en pantalla

La aplicación muestra:

- **Nombre del archivo** en la parte superior
- **Tiempo actual / Tiempo total** en formato HH:MM:SS
- **Frame actual / Total de frames**
- **Preview del video** escalado para ajustarse a la ventana

---

## Formatos soportados

### Entrada (videos):
- MP4
- AVI
- MOV
- MKV
- FLV
- WMV

### Salida (imágenes):
- PNG (recomendado para calidad)
- JPG/JPEG

---

## Requisitos del sistema

- Windows 7 o superior
- Si usas Python: Python 3.8 o superior
- Si usas el .exe: no requiere Python instalado

---

## Dependencias (solo para desarrollo)

- **opencv-python** (4.8.1.78): Procesamiento de video
- **Pillow** (10.1.0): Manejo de imágenes
- **pyinstaller** (6.3.0): Compilación a .exe

---

## Solución de problemas

### El video no se carga
- Verifica que el formato sea compatible
- Intenta con otro video para descartar archivo corrupto

### La reproducción va muy rápida o muy lenta
- Esto depende del FPS del video original
- Usa el slider para navegación precisa

### El .exe no se ejecuta
- Verifica que no esté bloqueado por el antivirus
- Intenta ejecutar como administrador
- Recompila con `build_exe.bat`

---

## Créditos

**Desarrollado por @cisnerosnow**

Basado en el script original de extracción de último frame de videos.

---

## Licencia

Proyecto de código abierto para uso personal y educativo.
