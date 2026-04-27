import requests
import time
import re
import numpy as np
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from webdriver_manager.chrome import ChromeDriverManager
from selenium_stealth import stealth
from config import API_URL, PRODUCTOS_A_MONITOREAR

def iniciar_chrome_sigiloso():
    print("🕵️ Iniciando Motor Sigiloso (Optimizado para Jumbo)...")
    options = ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    
    service = ChromeService(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    
    stealth(driver,
        languages=["es-CL", "es"],
        vendor="Google Inc.",
        platform="Win32",
        webgl_vendor="Intel Inc.",
        renderer="Intel Iris OpenGL Engine",
        fix_hairline=True,
    )
    return driver

def extraer_tarjetas_js(driver):
    # Tu script maestro de JavaScript que nunca falla
    script = """
    function getProductTexts() {
        let texts = [];
        let elements = Array.from(document.querySelectorAll('*')).filter(el => 
            el.children.length === 0 && el.textContent.includes('$')
        );
        elements.forEach(node => {
            let parent = node.parentElement;
            let depth = 0;
            while (parent && parent.innerText && parent.innerText.length < 400 && depth < 6) {
                if (parent.innerText.length > 20) {
                    texts.push(parent.innerText.replace(/\\n/g, ' | '));
                }
                parent = parent.parentElement;
                depth++;
            }
        });
        return [...new Set(texts)];
    }
    return getProductTexts();
    """
    return driver.execute_script(script)

def buscar_precio(driver, busqueda_especifica):
    url = f"https://www.jumbo.cl/busqueda?ft={busqueda_especifica.replace(' ', '%20')}"
    try:
        driver.get(url)
        time.sleep(6) 
        driver.execute_script("window.scrollBy(0, 800);")
        time.sleep(2)

        bloques_texto = extraer_tarjetas_js(driver)
        precios_encontrados = []
        palabras_requeridas = [p for p in busqueda_especifica.lower().split() if len(p) > 2]

        for texto in bloques_texto:
            texto_lower = texto.lower()
            if all(palabra in texto_lower for palabra in palabras_requeridas):
                matches = re.findall(r'\$\s*([\d\.]+)', texto)
                if matches:
                    val = int(matches[0].replace('.', ''))
                    if 450 < val < 40000:
                        precios_encontrados.append(val)
        
        if precios_encontrados:
            return round(np.mean(precios_encontrados[:3])) # Promedio de las mejores opciones
        return None
    except:
        return None

def enviar_a_api(prod_info, precio):
    payload = {
        "_id": prod_info["id"],
        "name": prod_info["name"],
        "category": {"id": prod_info["categoria_id"], "name": prod_info["categoria_nombre"]},
        "price_history": [{"supermarket": "Jumbo", "current_price": precio, "history_bucket": "hist_jumbo_2026"}]
    }
    try:
        res = requests.post(API_URL, json=payload)
        if res.status_code in [200, 201]:
            print(f"🚀 [API] {prod_info['name']} actualizado: ${precio}")
    except Exception as e:
        print(f"💥 Error API: {e}")

def ejecutar_bot():
    driver = iniciar_chrome_sigiloso()
    for p in PRODUCTOS_A_MONITOREAR:
        print(f"🔎 Analizando: {p['name']}...")
        precio = buscar_precio(driver, p["name"]) # Usamos el nombre para buscar
        if precio:
            enviar_a_api(p, precio)
        else:
            print(f"❌ No se encontró precio para {p['name']}")
    
    driver.quit()
    print("✅ Proceso terminado.")

if __name__ == "__main__":
    ejecutar_bot()