"""
Scraper minimalista para LinkedIn
Usa Selenium com login manual do usuário
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from typing import List, Dict
import time


class LinkedInScraper:
    """Scraper simplificado para LinkedIn"""
    
    def __init__(self):
        """Inicializa o driver do Chrome"""
        print("🌐 Inicializando navegador...")
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service)
        self.driver.maximize_window()
    
    def aguardar_login(self, url_busca: str) -> bool:
        """
        Abre LinkedIn e aguarda usuário fazer login manualmente
        
        Args:
            url_busca: URL da busca do Google com resultados
            
        Returns:
            True se login bem-sucedido
        """
        try:
            print("\n📱 Abrindo LinkedIn...")
            print("⏳ Por favor, faça login manualmente no navegador")
            print("   Após fazer login, pressione ENTER aqui no terminal...")
            
            # Abre URL da busca
            self.driver.get(url_busca)
            
            # Aguarda usuário confirmar login
            input("\n✋ Pressione ENTER após fazer login no LinkedIn: ")
            
            print("✅ Prosseguindo com coleta...")
            return True
            
        except Exception as e:
            print(f"❌ Erro: {e}")
            return False
    
    def extrair_perfis_visiveis(self, max_perfis: int = 20) -> List[Dict]:
        """
        Extrai dados básicos dos perfis visíveis na página
        
        Args:
            max_perfis: Número máximo de perfis para coletar
            
        Returns:
            Lista com dados dos perfis
        """
        perfis = []
        
        try:
            print(f"\n🔍 Buscando até {max_perfis} perfis...")
            
            # Rola a página para carregar mais resultados
            self._rolar_pagina()
            
            # Busca links do LinkedIn nos resultados
            links = self.driver.find_elements(By.XPATH, "//a[contains(@href, 'linkedin.com/in/')]")
            
            print(f"📊 Encontrados {len(links)} links")
            
            for i, link in enumerate(links[:max_perfis]):
                try:
                    url = link.get_attribute('href')
                    
                    # Pula se já coletou
                    if any(p.get('linkedin') == url for p in perfis):
                        continue
                    
                    print(f"  {i+1}. Coletando: {url[:50]}...")
                    
                    perfil = {
                        'nome': 'N/A',
                        'linkedin': url,
                        'cargo_atual': 'N/A',
                        'empresa_atual': 'N/A',
                        'status': 'Desconhecido'
                    }
                    
                    perfis.append(perfil)
                    
                except Exception as e:
                    print(f"  ⚠️ Erro ao processar perfil {i+1}: {e}")
                    continue
            
            print(f"\n✅ Coletados {len(perfis)} perfis")
            
        except Exception as e:
            print(f"❌ Erro na coleta: {e}")
        
        return perfis
    
    def _rolar_pagina(self):
        """Rola a página para carregar mais resultados"""
        try:
            for _ in range(3):
                self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                time.sleep(1)
        except:
            pass
    
    def fechar(self):
        """Fecha o navegador"""
        try:
            self.driver.quit()
            print("🔒 Navegador fechado")
        except:
            pass


def main():
    """Teste do scraper"""
    scraper = LinkedInScraper()
    
    # URL de teste
    url_teste = "https://www.google.com/search?q=site%3Abr.linkedin.com%2Fin%2F+gerente"
    
    if scraper.aguardar_login(url_teste):
        perfis = scraper.extrair_perfis_visiveis(max_perfis=5)
        
        print("\n📋 Perfis coletados:")
        for p in perfis:
            print(f"  - {p['linkedin']}")
    
    scraper.fechar()


if __name__ =="__main__":
    main()
