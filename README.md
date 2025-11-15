# Scribd PDF Downloader

Proyecto para automatizar la descarga de documentos de Scribd mediante capturas de pantalla de cada página del documento.

## 📋 Descripción

Este proyecto utiliza **undetected-chromedriver** y **Selenium** para automatizar la navegación en Scribd y capturar screenshots de todas las páginas de un documento, evitando las restricciones de descarga directa de la plataforma.

## 🚀 Características

- ✅ Navegación automatizada con Chrome sin detección
- ✅ Aceptación automática de cookies
- ✅ Captura de screenshots de páginas completas sin recortes
- ✅ Scroll inteligente para elementos grandes
- ✅ Método dual de captura (nativo + PIL como respaldo)
- ✅ Organización automática de archivos en carpeta `img/`

## 🛠️ Instalación

### Prerrequisitos

- Python 3.7 o superior
- Google Chrome instalado

### 1. Clonar o descargar el proyecto

```bash
# Si tienes el código, navega a la carpeta del proyecto
cd ruta/al/proyecto
```

### 2. Crear entorno virtual (recomendado)

```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# En Windows:
venv\Scripts\activate

# En macOS/Linux:
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
# Instalar las dependencias principales
pip install undetected-chromedriver
pip install selenium
pip install Pillow

# O instalar todas las dependencias con setuptools
pip install setuptools
```

### Lista completa de dependencias

- `undetected-chromedriver` - Para evitar la detección de automatización
- `selenium` - Para la automatización del navegador
- `Pillow (PIL)` - Para el procesamiento de imágenes y recortes
- `setuptools` - Para resolver problemas de distutils

## 📖 Uso

### 1. Configurar la URL

Edita el archivo `down_pdf.py` y modifica la variable `url` con el enlace del documento de Scribd que quieres descargar:

```python
url = "https://es.scribd.com/document/TU-DOCUMENTO-AQUI"
```

### 2. Ejecutar el script

```bash
# Con entorno virtual activado
python down_pdf.py
```

### 3. Proceso automático

El script ejecutará los siguientes pasos:

1. **Abre la página** - Navega al documento de Scribd
2. **Acepta cookies** - Hace clic automático en "Aceptar todo"
3. **Captura páginas** - Toma screenshots de todos los elementos `outer_page`

### 4. Resultados

Las imágenes se guardarán en la carpeta `img/` con nombres:
- `pagina_01.png`
- `pagina_02.png`
- `pagina_03.png`
- etc.

## 📁 Estructura del proyecto

```
proyecto/
├── down_pdf.py      # Script principal
├── pasos.txt        # Lista de pasos implementados
├── README.md        # Este archivo
├── venv/           # Entorno virtual (si se crea)
└── img/            # Carpeta de imágenes (se crea automáticamente)
    ├── pagina_01.png
    ├── pagina_02.png
    └── ...
```

## ⚙️ Configuración avanzada

### Ajustar tiempos de espera

Si tienes conexión lenta, puedes aumentar los tiempos de espera en `down_pdf.py`:

```python
time.sleep(3)  # Cambiar por un valor mayor, ej: time.sleep(5)
```

### Cambiar formato de imagen

Para cambiar el formato de salida, modifica la extensión en:

```python
filename = f"pagina_{i:02d}.jpg"  # Para JPEG en lugar de PNG
```

### Resolución de ventana

El script ajusta automáticamente el tamaño de ventana para elementos grandes, pero puedes modificarlo:

```python
driver.set_window_size(1920, 1080)  # Ancho x Alto
```

## 🐛 Solución de problemas

### Error: "No module named 'distutils'"
```bash
pip install setuptools
```

### Error: "PIL could not be resolved"
```bash
pip install Pillow
```

### Chrome no se abre o se cierra inmediatamente
- Verifica que Google Chrome esté instalado
- Cierra todas las instancias de Chrome antes de ejecutar
- Verifica que no haya conflictos con extensiones de Chrome

### Las imágenes salen cortadas
- El script incluye un método dual de captura para evitar esto
- Si persiste, aumenta el tiempo de espera en el código

### El botón de cookies no se encuentra
- El script continúa automáticamente si no encuentra el botón
- Verifica que la página esté cargando correctamente

## 📝 Notas importantes

- ⚠️ **Uso responsable**: Este script es para uso educativo y personal
- ⚠️ **Términos de servicio**: Respeta los términos de uso de Scribd
- ⚠️ **Velocidad**: No hagas ejecuciones muy frecuentes para evitar bloqueos
- ⚠️ **Calidad**: La calidad de las imágenes depende de la resolución de tu pantalla

## 🔧 Desarrollo

### Agregar nuevos pasos

Los pasos están documentados en `pasos.txt`. Para agregar funcionalidad:

1. Actualiza `pasos.txt` con el nuevo paso
2. Implementa el código en `down_pdf.py`
3. Añade manejo de errores apropiado
4. Actualiza esta documentación

### Estructura del código

El código sigue una estructura secuencial:
- Configuración inicial y driver
- Navegación y cookies
- Captura de screenshots
- Limpieza y cierre

## 📄 Licencia

Este proyecto es para uso educativo y personal. Respeta las leyes de derechos de autor y los términos de servicio de las plataformas utilizadas.