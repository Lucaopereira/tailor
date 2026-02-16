"""
App Gradio - Sistema de Recrutamento
Interface web para deploy
"""

import gradio as gr
from ia.query_builder import QueryBuilder
import os

# Inicializa query builder
query_builder = QueryBuilder()


def gerar_query(cargo, empresas_texto, atividades_texto, localidade, usar_ia):
    """
    Gera query de busca para LinkedIn
    
    Args:
        cargo: Cargo desejado
        empresas_texto: Empresas separadas por vírgula
        atividades_texto: Atividades separadas por vírgula
        localidade: Localização
        usar_ia: Se deve usar IA para gerar query
    
    Returns:
        Query formatada e URL do Google
    """
    try:
        # Valida campos
        if not cargo or not cargo.strip():
            return "❌ Por favor, preencha o cargo!", ""
        
        # Processa empresas
        empresas = [e.strip() for e in empresas_texto.split(',') if e.strip()]
        if not empresas:
            return "❌ Por favor, adicione pelo menos uma empresa!", ""
        
        # Processa atividades
        atividades = [a.strip() for a in atividades_texto.split(',') if a.strip()]
        
        # Gera query
        query = query_builder.build_query(
            cargo=cargo.strip(),
            empresas=empresas,
            atividades=atividades,
            localidade=localidade.strip(),
            use_ia=usar_ia
        )
        
        # Monta URL do Google
        import urllib.parse
        query_encoded = urllib.parse.quote(query)
        url = f"https://www.google.com/search?q={query_encoded}"
        
        # Retorna query e link
        resultado = f"✅ **Query Gerada com Sucesso!**\n\n```\n{query}\n```"
        
        return resultado, url
        
    except Exception as e:
        return f"❌ Erro: {str(e)}", ""


# Cria interface Gradio com tema escuro
with gr.Blocks(
    theme=gr.themes.Base(
        primary_hue="red",
        neutral_hue="slate",
    ).set(
        body_background_fill="*neutral_950",
        block_background_fill="*neutral_900",
        input_background_fill="*neutral_50",
        button_primary_background_fill="*primary_600",
        button_primary_background_fill_hover="*primary_700",
    ),
    title="Tailor - Recrutamento",
    css="""
        .gradio-container {
            font-family: 'Segoe UI', sans-serif !important;
        }
        .main-header {
            text-align: center;
            padding: 20px;
            border-bottom: 2px solid #DC143C;
            margin-bottom: 20px;
        }
        .main-title {
            font-size: 32px;
            font-weight: bold;
            color: white;
            margin-bottom: 5px;
        }
        .sub-title {
            font-size: 14px;
            color: #B0B0B0;
        }
        footer {
            text-align: center;
            color: #B0B0B0;
            padding: 20px;
            margin-top: 20px;
        }
    """
) as demo:
    
    # Header
    gr.HTML("""
        <div class="main-header">
            <div class="main-title">TAILOR</div>
            <div class="sub-title">Sistema de Recrutamento | Google X-Ray Search</div>
        </div>
    """)
    
    with gr.Row():
        with gr.Column(scale=1):
            # Campos de entrada
            cargo = gr.Textbox(
                label="🎯 Cargo",
                placeholder="Ex: Gerente de Manutenção",
                value="Gerente de Manutenção",
                info="Título da posição que está buscando"
            )
            
            empresas = gr.Textbox(
                label="🏢 Empresas Alvo",
                placeholder="Separe por vírgula",
                value="Kinross, CMOC, Equinox Gold, AMG Mineração",
                lines=2,
                info="Digite as empresas separadas por vírgula"
            )
            
            atividades = gr.Textbox(
                label="⚙️ Atividades & Skills",
                placeholder="Competências desejadas",
                value="Equipamentos Móveis, Frota, Linha Amarela, Mineração",
                lines=2,
                info="Habilidades e experiências buscadas"
            )
            
            localidade = gr.Textbox(
                label="📍 Localidade",
                placeholder="País ou região",
                value="Brasil",
                info="Local de atuação"
            )
            
            usar_ia = gr.Checkbox(
                label="🤖 Otimizar com IA (Claude ou Gemini)",
                value=False,
                info="Usa IA para gerar query mais eficiente"
            )
            
            # Botão de busca
            btn_buscar = gr.Button(
                "🔍 GERAR QUERY DE BUSCA",
                variant="primary",
                size="lg"
            )
        
        with gr.Column(scale=1):
            # Resultado
            resultado = gr.Markdown(
                label="📋 Query Gerada",
                value="Preencha os campos e clique em 'Gerar Query'"
            )
            
            # Link para abrir
            link_google = gr.Textbox(
                label="🔗 Link do Google",
                placeholder="URL será gerada aqui",
                interactive=False
            )
            
            btn_abrir = gr.Button(
                "🌐 ABRIR NO GOOGLE",
                variant="secondary",
                size="lg",
                link="https://google.com"  # Será atualizado dinamicamente
            )
    
    # Footer
    gr.HTML("""
        <footer>
            © 2026 Tailor - Made for People
        </footer>
    """)
    
    # Eventos
    def atualizar_e_gerar(cargo, empresas, atividades, localidade, usar_ia):
        resultado_texto, url = gerar_query(cargo, empresas, atividades, localidade, usar_ia)
        return resultado_texto, url
    
    btn_buscar.click(
        fn=atualizar_e_gerar,
        inputs=[cargo, empresas, atividades, localidade, usar_ia],
        outputs=[resultado, link_google]
    )


if __name__ == "__main__":
    # Inicia servidor
    demo.launch(
        server_name="0.0.0.0",  # Aceita conexões externas
        server_port=7861,  # 🔧 Porta alterada para evitar conflito
        share=True,  # ✅ Link público temporário ativo!
        show_error=True
    )
