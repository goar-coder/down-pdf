import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os
try:
    from PIL import Image
    import io
except ImportError:
    print("PIL (Pillow) no está instalado. Instalando...")
    import subprocess
    subprocess.check_call(["pip", "install", "Pillow"])
    from PIL import Image
    import io

# Paso 1: Definir la URL y abrir el sitio con undetected_chromedriver
url = "https://es.scribd.com/document/454192417/EXAMEN-INGLES-1-eso?_gl=1*l25zdn*_gcl_au*MTAzOTE2NDA0OC4xNzYyMjc4NTAy"

# Crear una instancia del driver
driver = uc.Chrome()

try:
    # Abrir la URL
    print(f"Abriendo la URL: {url}")
    driver.get(url)
    
    # Esperar un poco para que la página cargue completamente
    time.sleep(3)
    
    print("Página cargada exitosamente")
    print(f"Título de la página: {driver.title}")
    
    # Paso 2: Buscar y hacer clic en el botón de "Aceptar todo" para cookies
    try:
        print("Buscando el botón de aceptar cookies...")
        
        # Esperar hasta que aparezca el botón de cookies y hacer clic
        wait = WebDriverWait(driver, 10)
        accept_button = wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "osano-cm-accept-all"))
        )
        
        print("Botón de cookies encontrado, haciendo clic...")
        accept_button.click()
        print("Cookies aceptadas exitosamente")
        
        # Esperar un poco después de aceptar las cookies
        time.sleep(2)
        
    except Exception as cookie_error:
        print(f"No se pudo encontrar o hacer clic en el botón de cookies: {cookie_error}")
        print("Continuando sin aceptar cookies...")
    
    # Paso 3: Capturar screenshots de todos los elementos con clase "outer_page"
    try:
        print("Buscando elementos de páginas del documento...")
        
        # Crear carpeta img si no existe
        img_folder = "img"
        if not os.path.exists(img_folder):
            os.makedirs(img_folder)
            print(f"Carpeta '{img_folder}' creada")
        
        # Buscar todos los div con clase "outer_page"
        outer_page_elements = driver.find_elements(By.CLASS_NAME, "outer_page")
        print(f"Encontrados {len(outer_page_elements)} elementos con clase 'outer_page'")
        
        # Capturar screenshot de cada elemento
        for i, element in enumerate(outer_page_elements, 1):
            try:
                print(f"Capturando screenshot de página {i}/{len(outer_page_elements)}...")
                
                # Hacer scroll al elemento para asegurarse de que esté visible
                driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'start'});", element)
                time.sleep(2)  # Esperar más tiempo para que se cargue completamente
                
                # Obtener las dimensiones del elemento
                size = element.size
                location = element.location
                print(f"Elemento {i}: {size['width']}x{size['height']} píxeles")
                
                # Ajustar el viewport si es necesario para elementos grandes
                if size['height'] > 2000:  # Si el elemento es muy alto
                    driver.set_window_size(1920, max(1080, size['height'] + 200))
                    time.sleep(1)
                
                # Crear nombre del archivo
                filename = f"pagina_{i:02d}.png"
                filepath = os.path.join(img_folder, filename)
                
                # Método mejorado: Usar JavaScript para capturar el elemento completo
                try:
                    # Intentar con el método nativo de Selenium primero
                    element.screenshot(filepath)
                    print(f"Screenshot guardado (método 1): {filepath}")
                except Exception as method1_error:
                    print(f"Método 1 falló, intentando método alternativo...")
                    
                    # Método alternativo: Captura de pantalla completa y recorte
                    full_screenshot = driver.get_screenshot_as_png()
                    
                    # Abrir la imagen completa
                    image = Image.open(io.BytesIO(full_screenshot))
                    
                    # Calcular las coordenadas de recorte
                    left = location['x']
                    top = location['y']
                    right = left + size['width']
                    bottom = top + size['height']
                    
                    # Recortar la imagen
                    cropped_image = image.crop((left, top, right, bottom))
                    
                    # Guardar la imagen recortada
                    cropped_image.save(filepath)
                    print(f"Screenshot guardado (método 2): {filepath}")
                
            except Exception as screenshot_error:
                print(f"Error capturando screenshot de página {i}: {screenshot_error}")
        
        print(f"Captura completada. {len(outer_page_elements)} páginas procesadas.")
        
    except Exception as pages_error:
        print(f"Error buscando páginas del documento: {pages_error}")
    
    # Mantener el navegador abierto por un momento para verificar
    input("Presiona Enter para cerrar el navegador...")
    
except Exception as e:
    print(f"Error al abrir la página: {e}")
    
finally:
    # Cerrar el navegador
    driver.quit()
    print("Navegador cerrado")
