import requests
import time
import re
import numpy as np
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from webdriver_manager.chrome import ChromeDriverManager
from selenium_stealth import stealth
from selenium.webdriver.common.by import By # Importación faltante que causaba error
from config import API_URL, PRODUCTOS_A_MONITOREAR

def iniciar_chrome_sigiloso():
    print("🕵️ Motor Sigiloso Iniciado...")
    options = ChromeOptions()
    
    # --- CONFIGURACIÓN PARA CRON/SERVIDOR ---
    options.add_argument("--headless=new") # Corre sin abrir la ventana (necesario para GitHub/Render)
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    # ----------------------------------------
    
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
            fix_hairline=True)
    return driver

def extraer_tarjetas_js(driver):
    script = """
    function getProductTexts() {
        let texts = [];
        let elements = Array.from(document.querySelectorAll('*')).filter(el => el.children.length === 0 && el.textContent.includes('$'));
        elements.forEach(node => {
            let parent = node.parentElement;
            let depth = 0;
            while (parent && parent.innerText && parent.innerText.length < 400 && depth < 6) {
                if (parent.innerText.length > 20) { texts.push(parent.innerText.replace(/\\n/g, ' | ')); }
                parent = parent.parentElement;
                depth++;
            }
        });
        return [...new Set(texts)];
    }
    return getProductTexts();
    """
    return driver.execute_script(script)

def buscar_precio_mercado(driver, busqueda, mercado):
    base = "https://www.jumbo.cl" if mercado == "Jumbo" else "https://www.santaisabel.cl"
    url = f"{base}/busqueda?ft={busqueda.replace(' ', '%20')}"
    
    try:
        driver.get(url)
        print(f"⏳ Esperando que {mercado} responda...")
        time.sleep(12) 

        # Intentar cerrar carteles de cookies
        try:
            driver.find_element(By.ID, "onetrust-accept-btn-handler").click()
            time.sleep(1)
        except:
            pass

        driver.execute_script("window.scrollBy(0, 600);")
        time.sleep(3)

        bloques = extraer_tarjetas_js(driver)
        precios = []
        palabras_clave = [p for p in busqueda.lower().split() if len(p) > 2]

        for texto in bloques:
            t_low = texto.lower()
            if all(pk in t_low for pk in palabras_clave):
                matches = re.findall(r'\$\s*([\d\.]+)', texto)
                if matches:
                    val_str = matches[0].replace('.', '')
                    if val_str.isdigit():
                        val = int(val_str)
                        if 400 < val < 70000: # Subimos el rango por si buscas productos caros
                            precios.append(val)
        
        if precios:
            precio_final = round(np.mean(precios[:3]))
            print(f"💰 {mercado} pillado: ${precio_final}")
            return precio_final
        
        print(f"⚠️ {mercado} no mostró resultados para '{busqueda}'")
        return None
    except Exception as e:
        print(f"❌ Error crítico en {mercado}: {e}")
        return None

def enviar_a_api(prod, precio, mercado):
    payload = {
        "_id": prod["id"],
        "name": prod["name"],
        "category": {"id": prod["categoria_id"], "name": prod["categoria_nombre"]},
        "price_history": [{
            "supermarket": mercado,
            "current_price": precio,
            "history_bucket": f"hist_{mercado.lower()}_2026"
        }]
    }
    try:
        res = requests.post(API_URL, json=payload)
        if res.status_code in [200, 201]:
            print(f"🚀 [API] {prod['name']} en {mercado}: ${precio}")
    except Exception as e:
        print(f"💥 Error API: {e}")

def run():
    driver = iniciar_chrome_sigiloso()
    mercados = ["Jumbo", "Santa Isabel"]
    
    try:
        for p in PRODUCTOS_A_MONITOREAR:
            for m in mercados:
                print(f"🔍 Buscando: {p['name']} en {m}...")
                precio = buscar_precio_mercado(driver, p["name"], m)
                if precio:
                    enviar_a_api(p, precio, m)
        
    finally:
        driver.quit()
        print("✅ Proceso de comparación terminado.")

if __name__ == "__main__":
    run()