"""
Módulo de geração de queries para Google X-Ray Search
Usa Claude API ou Gemini API para criar queries otimizadas, com fallback manual
"""

import os
from typing import Dict, List, Optional

# Tentar importar Claude
try:
    from anthropic import Anthropic
    ANTHROPIC_AVAILABLE = True
except ImportError:
    ANTHROPIC_AVAILABLE = False

# Tentar importar Gemini
try:
    import google.generativeai as genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False


class QueryBuilder:
    """Construtor de queries para busca no Google"""
    
    def __init__(self, claude_key: Optional[str] = None, gemini_key: Optional[str] = None):
        """
        Inicializa o query builder com suporte a múltiplas APIs
        
        Args:
            claude_key: API key do Claude (opcional)
            gemini_key: API key do Gemini (opcional)
        """
        # Claude
        self.claude_key = claude_key or os.getenv('ANTHROPIC_API_KEY')
        self.claude_client = None
        
        if self.claude_key and ANTHROPIC_AVAILABLE:
            try:
                self.claude_client = Anthropic(api_key=self.claude_key)
                print("✅ Claude API inicializado")
            except Exception as e:
                print(f"⚠️ Erro ao inicializar Claude: {e}")
        
        # Gemini
        self.gemini_key = gemini_key or os.getenv('GOOGLE_API_KEY')
        self.gemini_model = None
        
        if self.gemini_key and GEMINI_AVAILABLE:
            try:
                genai.configure(api_key=self.gemini_key)
                self.gemini_model = genai.GenerativeModel('gemini-2.0-flash-exp')  # Modelo rápido e econômico
                print("✅ Gemini API inicializado")
            except Exception as e:
                print(f"⚠️ Erro ao inicializar Gemini: {e}")
    
    def build_query(
        self,
        cargo: str,
        empresas: List[str],
        atividades: List[str],
        localidade: str = "Brasil",
        use_ia: bool = True
    ) -> str:
        """
        Constrói a query de busca para o Google
        
        Ordem de prioridade:
        1. Claude (se disponível e habilitado)
        2. Gemini (se Claude não disponível)
        3. Manual (fallback)
        
        Args:
            cargo: Cargo desejado (ex: "Gerente de Manutenção")
            empresas: Lista de empresas alvo
            atividades: Lista de atividades/habilidades
            localidade: Localidade (padrão: Brasil)
            use_ia: Se True, tenta usar IA
            
        Returns:
            Query formatada para Google X-Ray search
        """
        if not use_ia:
            return self._build_manual(cargo, empresas, atividades, localidade)
        
        # Tenta Claude primeiro
        if self.claude_client:
            try:
                print("🤖 Usando Claude API...")
                return self._build_with_claude(cargo, empresas, atividades, localidade)
            except Exception as e:
                print(f"⚠️ Erro no Claude: {e}")
        
        # Fallback para Gemini
        if self.gemini_model:
            try:
                print("🤖 Usando Gemini API...")
                return self._build_with_gemini(cargo, empresas, atividades, localidade)
            except Exception as e:
                print(f"⚠️ Erro no Gemini: {e}")
        
        # Fallback final: manual
        print("📝 Usando geração manual...")
        return self._build_manual(cargo, empresas, atividades, localidade)
    
    def _build_with_claude(
        self,
        cargo: str,
        empresas: List[str],
        atividades: List[str],
        localidade: str
    ) -> str:
        """Usa Claude para gerar query otimizada"""
        
        prompt = self._create_prompt(cargo, empresas, atividades, localidade)
        
        message = self.claude_client.messages.create(
            model="claude-3-5-haiku-20241022",  # Modelo econômico (~20x mais barato)
            max_tokens=500,
            messages=[{"role": "user", "content": prompt}]
        )
        
        query = message.content[0].text.strip()
        query = query.strip('`').strip('"').strip("'")
        
        return query
    
    def _build_with_gemini(
        self,
        cargo: str,
        empresas: List[str],
        atividades: List[str],
        localidade: str
    ) -> str:
        """Usa Gemini para gerar query otimizada"""
        
        prompt = self._create_prompt(cargo, empresas, atividades, localidade)
        
        response = self.gemini_model.generate_content(prompt)
        
        query = response.text.strip()
        query = query.strip('`').strip('"').strip("'")
        
        return query
    
    def _create_prompt(
        self,
        cargo: str,
        empresas: List[str],
        atividades: List[str],
        localidade: str
    ) -> str:
        """Cria o prompt para as IAs"""
        
        return f"""Crie uma query de busca do Google X-Ray para encontrar perfis no LinkedIn brasileiro.

Parâmetros:
- Cargo: {cargo}
- Empresas: {', '.join(empresas)}
- Atividades/Skills: {', '.join(atividades)}
- Localidade: {localidade}

A query deve:
1. Começar com: site:br.linkedin.com/in/
2. Incluir o cargo entre aspas
3. Usar operador OR para atividades entre parênteses
4. Usar operador OR para empresas entre parênteses
5. Usar operador - para excluir termos irrelevantes (se aplicável)

Exemplo de formato:
site:br.linkedin.com/in/ "Cargo" ("Atividade1" OR "Atividade2") (Empresa1 OR Empresa2 OR Empresa3)

Retorne APENAS a query, sem explicações."""
    
    def _build_manual(
        self,
        cargo: str,
        empresas: List[str],
        atividades: List[str],
        localidade: str
    ) -> str:
        """Gera query manualmente usando template"""
        
        # Base da query
        query_parts = ['site:br.linkedin.com/in/']
        
        # Adiciona cargo
        if cargo:
            query_parts.append(f'"{cargo}"')
        
        # Adiciona atividades com OR
        if atividades:
            atividades_str = ' OR '.join([f'"{ativ}"' if ' ' in ativ else ativ 
                                         for ativ in atividades])
            query_parts.append(f'({atividades_str})')
        
        # Adiciona empresas com OR
        if empresas:
            empresas_str = ' OR '.join([f'"{emp}"' if ' ' in emp else emp 
                                       for emp in empresas])
            query_parts.append(f'({empresas_str})')
        
        # Junta tudo
        query = ' '.join(query_parts)
        
        return query


def main():
    """Teste do módulo"""
    builder = QueryBuilder()
    
    # Teste com exemplo fornecido
    query = builder.build_query(
        cargo="Gerente de Manutenção",
        empresas=["Kinross", "CMOC", "Equinox Gold", "AMG Mineração"],
        atividades=["Equipamentos Móveis", "Frota", "Linha Amarela"],
        localidade="Brasil",
        use_ia=False  # Teste manual primeiro
    )
    
    print("Query gerada:")
    print(query)


if __name__ == "__main__":
    main()
