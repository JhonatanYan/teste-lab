import streamlit as st
import json
import os

# Configuração da Página
st.set_page_config(page_title="Laboratório Profissional", layout="wide")

# --- BANCO DE DADOS SIMULADO ---
def carregar_dados():
    if os.path.exists('pacientes.json'):
        with open('pacientes.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def salvar_dados(dados):
    with open('pacientes.json', 'w', encoding='utf-8') as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)

# --- LISTA DE EXAMES ---
EXAMES = {
    "Hemograma Completo": {"preco": 45.00, "materiais": ["Seringa", "Agulha", "Tubo Roxo"]},
    "Glicemia": {"preco": 25.00, "materiais": ["Lanceta", "Tira Reagente", "Algodão"]},
    "Eletrocardiograma": {"preco": 120.00, "materiais": ["Eletrodos", "Gel", "Papel ECG"]}
}

# --- INTERFACE ---
st.title("🏥 Sistema Laboratorial Interno")

menu = st.sidebar.selectbox("Menu", ["Cadastrar Paciente", "Listar Pacientes", "Relatório Financeiro"])

if menu == "Cadastrar Paciente":
    st.header("Novo Cadastro")
    
    col1, col2 = st.columns(2)
    with col1:
        nome = st.text_input("Nome Completo")
        cpf = st.text_input("CPF")
    with col2:
        idade = st.number_input("Idade", min_value=0, max_value=120)
        exame_escolhido = st.selectbox("Selecione o Exame", list(EXAMES.keys()))

    if st.button("Finalizar Cadastro"):
        if nome and cpf:
            dados = carregar_dados()
            novo_paciente = {
                "nome": nome,
                "cpf": cpf,
                "idade": idade,
                "exame": exame_escolhido,
                "valor": EXAMES[exame_escolhido]["preco"]
            }
            dados.append(novo_paciente)
            salvar_dados(dados)
            st.success(f"Paciente {nome} cadastrado com sucesso!")
            st.balloons()
        else:
            st.error("Por favor, preencha todos os campos.")

elif menu == "Listar Pacientes":
    st.header("Pacientes Cadastrados")
    dados = carregar_dados()
    if dados:
        st.table(dados)
    else:
        st.info("Nenhum paciente encontrado.")

elif menu == "Relatório Financeiro":
    st.header("Resumo de Faturamento")
    dados = carregar_dados()
    total = sum(p['valor'] for p in dados)
    st.metric(label="Faturamento Total", value=f"R$ {total:.2f}")