"""
Pipeline - Orquestrador do Sistema de Recrutamento
Conecta interface, IA, obtenção, scraping e exportação
"""

import os
import sys
from typing import Dict, List

# Configura encoding para Windows
if os.name == 'nt':
    import codecs
    sys.stdout.reconfigure(encoding='utf-8') if hasattr(sys.stdout, 'reconfigure') else None

# Adiciona pastas ao path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ia.query_builder import QueryBuilder
from obtencao.obtencao import BuscaGoogle
from obtencao.linkedin_scraper import LinkedInScraper
from tratamento.tratamento import TratamentoDados
from export.exportador import ExportadorExcel
from interface.interface import InterfaceRecrutamento


class PipelineRecrutamento:
    """Pipeline que orquestra todo o fluxo do sistema"""
    
    def __init__(self):
        """Inicializa o pipeline com todos os módulos"""
        print("🚀 Inicializando Pipeline de Recrutamento...")
        
        # Inicializa módulos
        self.query_builder = QueryBuilder()
        self.busca = BuscaGoogle()
        self.tratamento = TratamentoDados()
        self.exportador = ExportadorExcel()
        self.ultima_url = None  # Guarda última URL de busca
        
        print("✅ Pipeline inicializado com sucesso!")
    
    def executar_busca(self, dados: Dict) -> str:
        """
        Executa o fluxo completo de busca
        
        Args:
            dados: Dicionário com parâmetros da busca
                - cargo: str
                - empresas: List[str]
                - atividades: List[str]
                - localidade: str
                - usar_ia: bool
                
        Returns:
            Query gerada
        """
        print("\n" + "="*60)
        print("🔄 INICIANDO PROCESSO DE BUSCA")
        print("="*60)
        
        try:
            # Passo 1: Gerar query
            print("\n📝 Passo 1: Gerando query...")
            print(f"   Cargo: {dados['cargo']}")
            print(f"   Empresas: {len(dados['empresas'])} empresa(s)")
            print(f"   Atividades: {len(dados['atividades'])} atividade(s)")
            print(f"   IA habilitada: {'Sim' if dados['usar_ia'] else 'Não'}")
            
            query = self.query_builder.build_query(
                cargo=dados['cargo'],
                empresas=dados['empresas'],
                atividades=dados['atividades'],
                localidade=dados['localidade'],
                use_ia=dados['usar_ia']
            )
            
            print(f"\n✅ Query gerada com sucesso!")
            print(f"📋 Query: {query}")
            
            # Passo 2: Executar busca
            print("\n🔍 Passo 2: Abrindo navegador...")
            sucesso = self.busca.executar_busca(query)
            
            if sucesso:
                print("\n✅ Busca executada com sucesso!")
                # Guarda URL para scraping posterior
                self.ultima_url = self.busca.ultima_url
            else:
                print("\n❌ Erro ao executar busca")
            
            print("\n" + "="*60)
            print("✅ PROCESSO CONCLUÍDO")
            print("="*60 + "\n")
            
            return query
            
        except Exception as e:
            print(f"\n❌ Erro no pipeline: {e}")
            raise
    
    def coletar_e_exportar(self, max_perfis: int = 20) -> str:
        """
        Coleta perfis e exporta para Excel
        
        Args:
            max_perfis: Número máximo de perfis para coletar
            
        Returns:
           Caminho do arquivo Excel gerado
        """
        print("\n" + "="*60)
        print("📊 INICIANDO COLETA E EXPORTAÇÃO")
        print("="*60)
        
        if not self.ultima_url:
            print("❌ Faça uma busca primeiro!")
            return ""
        
        scraper = None
        try:
            # Passo 1: Scraping
            print("\n🤖 Iniciando scraper...")
            scraper = LinkedInScraper()
            
            if scraper.aguardar_login(self.ultima_url):
                perfis = scraper.extrair_perfis_visiveis(max_perfis=max_perfis)
                
                if perfis:
                    # Passo 2: Exportar
                    print("\n📊 Exportando para Excel...")
                    arquivo = self.exportador.exportar_candidatos(perfis)
                    
                    print("\n" + "="*60)
                    print("✅ COLETA E EXPORTAÇÃO CONCLUÍDAS")
                    print(f"📄 Arquivo: {arquivo}")
                    print("="*60 + "\n")
                    
                    return arquivo
                else:
                    print("⚠️ Nenhum perfil coletado")
                    return ""
            
        except Exception as e:
            print(f"\n❌ Erro: {e}")
            return ""
        finally:
            if scraper:
                scraper.fechar()


def main():
    """Função principal - inicia o sistema"""
    print("=" * 62)
    print("=             SISTEMA DE RECRUTAMENTO                       =")
    print("=               Google X-Ray Search                         =")
    print("=" * 62)
    print()
    
    # Inicializa pipeline
    pipeline = PipelineRecrutamento()
    
    # Cria interface passando os callbacks do pipeline
    interface = InterfaceRecrutamento(
        callback_buscar=pipeline.executar_busca,
        callback_coletar=pipeline.coletar_e_exportar
    )
    
    # Inicia interface
    print("\n🖥️  Abrindo interface gráfica...")
    interface.executar()


if __name__ == "__main__":
    main()
