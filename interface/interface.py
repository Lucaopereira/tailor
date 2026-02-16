"""
Módulo de interface gráfica do usuário
Interface Tkinter premium com branding Tailor
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, font as tkfont
from typing import Callable, Dict
import sys
import os

# Adiciona o diretório pai ao path para importar pipeline
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class TailorTheme:
    """Tema visual da Tailor"""
    # Cores principais
    PRIMARY_RED = "#DC143C"  # Vermelho Tailor
    DARK_BG = "#0A0A0A"      # Preto principal (fundo)
    CARD_BG = "#2A2A2A"      # Cinza escuro para cards (era #1A1A1A - muito preto)
    INPUT_BG = "#FFFFFF"     # Branco para inputs (melhor legibilidade)
    INPUT_TEXT = "#000000"   # Texto preto nos inputs
    TEXT_PRIMARY = "#FFFFFF"  # Texto principal (branco)
    TEXT_SECONDARY = "#B0B0B0"  # Texto secundário (cinza)
    BORDER = "#E0E0E0"       # Bordas claras para inputs brancos
    HOVER_RED = "#FF1744"    # Vermelho hover
    SUCCESS = "#00C853"      # Verde sucesso
    
    # Fontes
    FONT_FAMILY = "Segoe UI"
    FONT_TITLE = (FONT_FAMILY, 18, "bold")  # Reduzido de 24
    FONT_SUBTITLE = (FONT_FAMILY, 9, "normal")  # Reduzido de 11
    FONT_LABEL = (FONT_FAMILY, 9, "bold")  # Reduzido de 10
    FONT_INPUT = (FONT_FAMILY, 9)  # Reduzido de 10
    FONT_BUTTON = (FONT_FAMILY, 11, "bold")  # Reduzido de 12
    FONT_PREVIEW = ("Consolas", 8)  # Reduzido de 9


class CustomEntry(tk.Frame):
    """Campo de entrada customizado com estilo Tailor"""
    
    def __init__(self, parent, placeholder="", height=1, **kwargs):
        super().__init__(parent, bg=TailorTheme.CARD_BG)
        
        self.entry = tk.Text(
            self,
            height=height,
            font=TailorTheme.FONT_INPUT,
            bg=TailorTheme.INPUT_BG,  # BRANCO
            fg=TailorTheme.INPUT_TEXT,  # PRETO
            insertbackground=TailorTheme.PRIMARY_RED,
            relief=tk.FLAT,
            padx=12,
            pady=10,
            wrap=tk.WORD,
            **kwargs
        )
        self.entry.pack(fill=tk.BOTH, expand=True)
        
        # Borda interna
        self.config(
            highlightbackground=TailorTheme.BORDER,
            highlightthickness=2,
            bg=TailorTheme.INPUT_BG
        )
        
        # Efeito hover
        self.entry.bind("<Enter>", lambda e: self.config(highlightbackground=TailorTheme.HOVER_RED))
        self.entry.bind("<Leave>", lambda e: self.config(highlightbackground=TailorTheme.BORDER))
        self.entry.bind("<FocusIn>", lambda e: self.config(highlightbackground=TailorTheme.PRIMARY_RED, highlightthickness=2))
        self.entry.bind("<FocusOut>", lambda e: self.config(highlightbackground=TailorTheme.BORDER, highlightthickness=2))
    
    def get(self):
        """Retorna o conteúdo"""
        return self.entry.get("1.0", tk.END).strip()
    
    def insert(self, index, text):
        """Insere texto"""
        self.entry.insert(index, text)


class InterfaceRecrutamento:
    """Interface gráfica premium para busca de candidatos"""
    
    def __init__(self, callback_buscar: Callable, callback_coletar: Callable = None):
        """
        Inicializa a interface
        
        Args:
            callback_buscar: Função a ser chamada ao clicar em buscar
            callback_coletar: Função a ser chamada para coletar e exportar
        """
        self.callback_buscar = callback_buscar
        self.callback_coletar = callback_coletar
        self.root = tk.Tk()
        self.root.title("Tailor - Sistema de Recrutamento")
        self.root.geometry("800x700")  # Altura final ajustada
        self.root.resizable(False, False)
        self.root.configure(bg=TailorTheme.DARK_BG)
        
        # Configura ícone se existir
        try:
            # self.root.iconbitmap("icon.ico")
            pass
        except:
            pass
        
        self._criar_interface()
    
    def _criar_interface(self):
        """Cria todos os elementos da interface"""
        
        # Header com logo e título
        self._criar_header()
        
        # Container principal
        container = tk.Frame(self.root, bg=TailorTheme.DARK_BG)
        container.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 10))  # Mínimo
        
        # Card principal
        card = tk.Frame(
            container,
            bg=TailorTheme.CARD_BG,
            highlightbackground=TailorTheme.BORDER,
            highlightthickness=1
        )
        card.pack(fill=tk.BOTH, expand=True)
        
        # Conteúdo do card
        content = tk.Frame(card, bg=TailorTheme.CARD_BG)
        content.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)  # Mínimo
        
        # Campo: Cargo
        self._criar_label(content, "Cargo", "Título da posição que está buscando", 0)
        self.entry_cargo = CustomEntry(content, height=1)
        self.entry_cargo.pack(fill=tk.X, pady=(0, 8))  # Compacto
        self.entry_cargo.insert("1.0", "Gerente de Manutenção")
        
        # Campo: Empresas
        self._criar_label(content, "Empresas Alvo", "Separe múltiplas empresas por vírgula", 1)
        self.entry_empresas = CustomEntry(content, height=2)
        self.entry_empresas.pack(fill=tk.X, pady=(0, 8))  # Compacto
        self.entry_empresas.insert(
            "1.0",
            "Kinross, CMOC, Equinox Gold, AMG Mineração, Jota Mendes, Lundin Mining, Mineração Maracá"
        )
        
        # Campo: Atividades
        self._criar_label(content, "Atividades & Skills", "Competências e experiências desejadas", 2)
        self.entry_atividades = CustomEntry(content, height=2)
        self.entry_atividades.pack(fill=tk.X, pady=(0, 8))  # Compacto
        self.entry_atividades.insert(
            "1.0",
            "Equipamentos Móveis, Frota, Linha Amarela, Mineração"
        )
        
        # Campo: Localidade
        self._criar_label(content, "Localidade", "País ou região de atuação", 3)
        self.entry_localidade = CustomEntry(content, height=1)
        self.entry_localidade.pack(fill=tk.X, pady=(0, 8))  # Compacto
        self.entry_localidade.insert("1.0", "Brasil")
        
        # Opções avançadas
        opcoes_frame = tk.Frame(content, bg=TailorTheme.CARD_BG)
        opcoes_frame.pack(fill=tk.X, pady=(0, 8))  # Compacto
        
        # Checkbox estilizado para IA
        self.var_usar_ia = tk.BooleanVar(value=False)
        check_frame = tk.Frame(opcoes_frame, bg=TailorTheme.CARD_BG)
        check_frame.pack(side=tk.LEFT)
        
        check = tk.Checkbutton(
            check_frame,
            text="  Otimizar com IA (Claude)",
            variable=self.var_usar_ia,
            font=TailorTheme.FONT_INPUT,
            bg=TailorTheme.CARD_BG,
            fg=TailorTheme.TEXT_SECONDARY,
            selectcolor=TailorTheme.CARD_BG,
            activebackground=TailorTheme.CARD_BG,
            activeforeground=TailorTheme.PRIMARY_RED,
            cursor="hand2",
            borderwidth=0,
            highlightthickness=0
        )
        check.pack()
        
        # Botão de busca premium
        self._criar_botao_buscar(content)
        
        # Preview da query
        self._criar_preview(content)
        
        # Footer
        self._criar_footer()
    
    def _criar_header(self):
        """Cria header com branding Tailor"""
        header = tk.Frame(self.root, bg=TailorTheme.DARK_BG)
        header.pack(fill=tk.X, padx=20, pady=(8, 5))  # Compactado
        
        # Logo e tagline em linha única
        logo_line = tk.Frame(header, bg=TailorTheme.DARK_BG)
        logo_line.pack(fill=tk.X)
        
        logo_label = tk.Label(
            logo_line,
            text="TAILOR",
            font=(TailorTheme.FONT_FAMILY, 16, "bold"),  # Menor
            fg=TailorTheme.TEXT_PRIMARY,
            bg=TailorTheme.DARK_BG
        )
        logo_label.pack(side=tk.LEFT)
        
        tagline_label = tk.Label(
            logo_line,
            text="  made for people",
            font=(TailorTheme.FONT_FAMILY, 8, "normal"),  # Bem menor
            fg=TailorTheme.TEXT_SECONDARY,
            bg=TailorTheme.DARK_BG
        )
        tagline_label.pack(side=tk.LEFT, anchor=tk.S, pady=(0, 2))
        
        # Título principal - mais compacto
        titulo = tk.Label(
            header,
            text="Sistema de Recrutamento | Google X-Ray Search",  # Tudo em uma linha
            font=(TailorTheme.FONT_FAMILY, 14, "bold"),  # Menor
            fg=TailorTheme.TEXT_PRIMARY,
            bg=TailorTheme.DARK_BG
        )
        titulo.pack(anchor=tk.W, pady=(3, 0))  # Mínimo, pady=(5, 0))
    
    def _criar_label(self, parent, titulo: str, descricao: str, index: int):
        """Cria label estilizado para campo"""
        label_frame = tk.Frame(parent, bg=TailorTheme.CARD_BG)
        label_frame.pack(fill=tk.X, pady=(0, 5))  # Compacto
        
        # Título do campo (VERMELHO)
        titulo_label = tk.Label(
            label_frame,
            text=titulo,
            font=TailorTheme.FONT_LABEL,
            fg=TailorTheme.PRIMARY_RED,  # VERMELHO
            bg=TailorTheme.CARD_BG
        )
        titulo_label.pack(anchor=tk.W)
        
        # Descrição
        desc_label = tk.Label(
            label_frame,
            text=descricao,
            font=(TailorTheme.FONT_FAMILY, 9),
            fg=TailorTheme.TEXT_SECONDARY,
            bg=TailorTheme.CARD_BG
        )
        desc_label.pack(anchor=tk.W)
    
    def _criar_botao_buscar(self, parent):
        """Cria botão de busca com efeito hover"""
        btn_frame = tk.Frame(parent, bg=TailorTheme.CARD_BG)
        btn_frame.pack(fill=tk.X, pady=(3, 8))  # Mínimo
        
        self.btn_buscar = tk.Button(
            btn_frame,
            text="🔍  BUSCAR CANDIDATOS",
            command=self._on_buscar,
            font=TailorTheme.FONT_BUTTON,
            bg=TailorTheme.PRIMARY_RED,
            fg=TailorTheme.TEXT_PRIMARY,
            activebackground=TailorTheme.HOVER_RED,
            activeforeground=TailorTheme.TEXT_PRIMARY,
            cursor="hand2",
            relief=tk.FLAT,
            padx=25,  # Reduzido
            pady=10,  # Reduzido
            borderwidth=0
        )
        self.btn_buscar.pack(fill=tk.X)
        
        # Efeito hover
        self.btn_buscar.bind("<Enter>", lambda e: self.btn_buscar.config(bg=TailorTheme.HOVER_RED))
        self.btn_buscar.bind("<Leave>", lambda e: self.btn_buscar.config(bg=TailorTheme.PRIMARY_RED))
        
        # Botão de Coletar (se callback disponível)
        if self.callback_coletar:
            self.btn_coletar = tk.Button(
                btn_frame,
                text="📊  COLETAR E EXPORTAR",
                command=self._on_coletar,
                font=TailorTheme.FONT_INPUT,
                bg=TailorTheme.CARD_BG,
                fg=TailorTheme.PRIMARY_RED,
                activebackground=TailorTheme.HOVER_RED,
                activeforeground=TailorTheme.TEXT_PRIMARY,
                cursor="hand2",
                relief=tk.FLAT,
                padx=20,
                pady=8,
                borderwidth=1,
                highlightbackground=TailorTheme.PRIMARY_RED,
                highlightthickness=1
            )
            self.btn_coletar.pack(fill=tk.X, pady=(8, 0))
            
            # Efeito hover
            self.btn_coletar.bind("<Enter>", lambda e: self.btn_coletar.config(
                bg=TailorTheme.HOVER_RED,
                fg=TailorTheme.TEXT_PRIMARY
            ))
            self.btn_coletar.bind("<Leave>", lambda e: self.btn_coletar.config(
                bg=TailorTheme.CARD_BG,
                fg=TailorTheme.PRIMARY_RED
            ))
    
    def _on_coletar(self):
        """Callback quando usuário clica em coletar"""
        if not self.callback_coletar:
            return
        
        # Feedback visual
        self.btn_coletar.config(text="⏳  COLETANDO...", state=tk.DISABLED)
        self.root.update()
        
        try:
            # Chama callback (pode demorar)
            arquivo = self.callback_coletar(max_perfis=20)
            
            if arquivo:
                # Sucesso
                self.btn_coletar.config(text="✓  EXPORTADO!", bg=TailorTheme.SUCCESS)
                self._mostrar_erro(f"✅ Arquivo salvo:\n{arquivo}")
            else:
                self.btn_coletar.config(text="📊  COLETAR E EXPORTAR", state=tk.NORMAL)
                
        except Exception as e:
            self._mostrar_erro(f"Erro ao coletar:\n{str(e)}")
            self.btn_coletar.config(text="📊  COLETAR E EXPORTAR", state=tk.NORMAL)
        
        # Restaura após 2s
        self.root.after(2000, lambda: self.btn_coletar.config(
            text="📊  COLETAR E EXPORTAR",
            bg=TailorTheme.CARD_BG,
            state=tk.NORMAL
        ))
    
    def _criar_preview(self, parent):
        """Cria área de preview da query"""
        preview_frame = tk.Frame(parent, bg=TailorTheme.CARD_BG)
        preview_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 0))  # Sem padding extra
        
        # Label (VERMELHO)
        label = tk.Label(
            preview_frame,
            text="Preview da Query",
            font=TailorTheme.FONT_LABEL,
            fg=TailorTheme.PRIMARY_RED,  # VERMELHO
            bg=TailorTheme.CARD_BG
        )
        label.pack(anchor=tk.W, pady=(0, 5))  # Compacto
        
        # Text area
        preview_container = tk.Frame(
            preview_frame,
            bg=TailorTheme.INPUT_BG,
            highlightbackground=TailorTheme.BORDER,
            highlightthickness=2
        )
        preview_container.pack(fill=tk.BOTH, expand=True)
        
        self.text_preview = tk.Text(
            preview_container,
            height=2,  # Ainda mais compacto
            font=TailorTheme.FONT_PREVIEW,
            bg=TailorTheme.INPUT_BG,  # BRANCO
            fg=TailorTheme.INPUT_TEXT,  # PRETO
            relief=tk.FLAT,
            padx=12,
            pady=10,
            wrap=tk.WORD,
            state=tk.DISABLED
        )
        self.text_preview.pack(fill=tk.BOTH, expand=True)
    
    def _criar_footer(self):
        """Cria rodapé"""
        footer = tk.Frame(self.root, bg=TailorTheme.DARK_BG)
        footer.pack(fill=tk.X, padx=30, pady=(10, 20))
        
        footer_text = tk.Label(
            footer,
            text="© 2026 Tailor - Made for People",
            font=(TailorTheme.FONT_FAMILY, 9),
            fg=TailorTheme.TEXT_SECONDARY,
            bg=TailorTheme.DARK_BG
        )
        footer_text.pack()
    
    def _on_buscar(self):
        """Callback quando usuário clica em buscar"""
        # Coleta dados
        dados = self.coletar_dados()
        
        # Valida
        if not dados['cargo']:
            self._mostrar_erro("Por favor, preencha o cargo!")
            return
        
        if not dados['empresas']:
            self._mostrar_erro("Por favor, adicione pelo menos uma empresa!")
            return
        
        # Feedback visual
        self.btn_buscar.config(text="⏳  PROCESSANDO...", state=tk.DISABLED)
        self.root.update()
        
        # Chama callback do pipeline
        try:
            query = self.callback_buscar(dados)
            
            # Mostra preview da query
            self.mostrar_preview(query)
            
            # Restaura botão
            self.btn_buscar.config(text="✓  BUSCA EXECUTADA", bg=TailorTheme.SUCCESS)
            self.root.after(2000, lambda: self.btn_buscar.config(
                text="🔍  BUSCAR CANDIDATOS",
                bg=TailorTheme.PRIMARY_RED,
                state=tk.NORMAL
            ))
            
        except Exception as e:
            self._mostrar_erro(f"Erro ao executar busca:\n{str(e)}")
            self.btn_buscar.config(text="🔍  BUSCAR CANDIDATOS", state=tk.NORMAL)
    
    def _mostrar_erro(self, mensagem: str):
        """Mostra mensagem de erro estilizada"""
        # Cria janela customizada
        erro = tk.Toplevel(self.root)
        erro.title("Atenção")
        erro.geometry("400x150")
        erro.configure(bg=TailorTheme.DARK_BG)
        erro.resizable(False, False)
        
        # Centraliza
        erro.transient(self.root)
        erro.grab_set()
        
        # Conteúdo
        tk.Label(
            erro,
            text="⚠️",
            font=(TailorTheme.FONT_FAMILY, 32),
            fg=TailorTheme.PRIMARY_RED,
            bg=TailorTheme.DARK_BG
        ).pack(pady=(20, 10))
        
        tk.Label(
            erro,
            text=mensagem,
            font=TailorTheme.FONT_INPUT,
            fg=TailorTheme.TEXT_PRIMARY,
            bg=TailorTheme.DARK_BG
        ).pack(pady=(0, 20))
        
        tk.Button(
            erro,
            text="OK",
            command=erro.destroy,
            font=TailorTheme.FONT_BUTTON,
            bg=TailorTheme.PRIMARY_RED,
            fg=TailorTheme.TEXT_PRIMARY,
            relief=tk.FLAT,
            padx=40,
            pady=10,
            cursor="hand2"
        ).pack()
    
    def coletar_dados(self) -> Dict:
        """Coleta dados dos campos da interface"""
        return {
            'cargo': self.entry_cargo.get().strip(),
            'empresas': [e.strip() for e in self.entry_empresas.get().split(',') if e.strip()],
            'atividades': [a.strip() for a in self.entry_atividades.get().split(',') if a.strip()],
            'localidade': self.entry_localidade.get().strip(),
            'usar_ia': self.var_usar_ia.get()
        }
    
    def mostrar_preview(self, query: str):
        """Mostra preview da query gerada"""
        self.text_preview.config(state=tk.NORMAL)
        self.text_preview.delete("1.0", tk.END)
        self.text_preview.insert("1.0", query)
        self.text_preview.config(state=tk.DISABLED)
    
    def executar(self):
        """Inicia o loop da interface"""
        self.root.mainloop()


def main():
    """Teste da interface"""
    def callback_teste(dados):
        print("Dados coletados:", dados)
        return "Query de teste"
    
    app = InterfaceRecrutamento(callback_teste)
    app.executar()


if __name__ == "__main__":
    main()
