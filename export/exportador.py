"""
Exportador minimalista para Excel
"""

import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from datetime import datetime
import os
from typing import List, Dict


class ExportadorExcel:
    """Exporta perfis para Excel formatado"""
    
    def __init__(self, pasta_destino='export/'):
        """Inicializa exportador"""
        self.pasta_destino = pasta_destino
        
        # Cria pasta se não existir
        os.makedirs(pasta_destino, exist_ok=True)
    
    def exportar_candidatos(self, candidatos: List[Dict], empresas_alvo: List[str] = []) -> str:
        """
        Exporta candidatos para Excel
        
        Args:
            candidatos: Lista de perfis colet ados
            empresas_alvo: Lista de empresas-alvo para análise
            
        Returns:
            Caminho do arquivo gerado
        """
        if not candidatos:
            print("⚠️ Nenhum candidato para exportar")
            return ""
        
        # Nome do arquivo com timestamp
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
        nome_arquivo = f"candidatos_{timestamp}.xlsx"
        caminho_completo = os.path.join(self.pasta_destino, nome_arquivo)
        
        print(f"\n📊 Exportando {len(candidatos)} candidatos...")
        
        # Cria workbook
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "Candidatos"
        
        # Cabeçalhos
        cabecalhos = [
            'Nome',
            'LinkedIn',
            'Cargo Atual',
            'Empresa Atual',
            'Status',
            'Data Coleta'
        ]
        
        # Estilo do cabeçalho
        header_fill = PatternFill(start_color="DC143C", end_color="DC143C", fill_type="solid")
        header_font = Font(bold=True, color="FFFFFF", size=11)
        
        # Escreve cabeçalhos
        for col, header in enumerate(cabecalhos, 1):
            cell = ws.cell(row=1, column=col)
            cell.value = header
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center', vertical='center')
        
        # Escreve dados
        for row, candidato in enumerate(candidatos, 2):
            ws.cell(row=row, column=1, value=candidato.get('nome', 'N/A'))
            ws.cell(row=row, column=2, value=candidato.get('linkedin', ''))
            ws.cell(row=row, column=3, value=candidato.get('cargo_atual', 'N/A'))
            ws.cell(row=row, column=4, value=candidato.get('empresa_atual', 'N/A'))
            ws.cell(row=row, column=5, value=candidato.get('status', 'Desconhecido'))
            ws.cell(row=row, column=6, value=timestamp)
        
        # Ajusta largura das colunas
        ws.column_dimensions['A'].width = 25  # Nome
        ws.column_dimensions['B'].width = 50  # LinkedIn
        ws.column_dimensions['C'].width = 30  # Cargo
        ws.column_dimensions['D'].width = 25  # Empresa
        ws.column_dimensions['E'].width = 15  # Status
        ws.column_dimensions['F'].width = 18  # Data
        
        # Adiciona filtros
        ws.auto_filter.ref = ws.dimensions
        
        # Salva
        wb.save(caminho_completo)
        
        print(f"✅ Arquivo salvo: {caminho_completo}")
        
        return caminho_completo


def main():
    """Teste do exportador"""
    exportador = ExportadorExcel()
    
    # Dados de teste
    candidatos_teste = [
        {
            'nome': 'João Silva',
            'linkedin': 'https://br.linkedin.com/in/joaosilva',
            'cargo_atual': 'Gerente de Manutenção',
            'empresa_atual': 'Kinross',
            'status': 'Empregado'
        },
        {
            'nome': 'Maria Santos',
            'linkedin': 'https://br.linkedin.com/in/mariasantos',
            'cargo_atual': 'Coordenador de Frota',
            'empresa_atual': 'CMOC',
            'status': 'Empregado'
        }
    ]
    
    arquivo = exportador.exportar_candidatos(candidatos_teste)
    print(f"\n📄 Arquivo gerado: {arquivo}")


if __name__ == "__main__":
    main()
