import streamlit as st
import json
import os

FILE_NAME = "transactions.json"

# --- Funções de Dados ---
def load_data():
    if not os.path.exists(FILE_NAME): return []
    with open(FILE_NAME, "r") as f: 
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_data(data):
    with open(FILE_NAME, "w") as f: 
        json.dump(data, f, indent=4)

# --- Configuração da Página ---
st.set_page_config(page_title="Gestor Financeiro", page_icon="💰")
st.title("💰 Gestor de Finanças Pessoal")

# Carrega os dados
data = load_data()

# Adicionar Transação ---
st.subheader("Adicionar Nova Transação")
with st.form("add_transaction_form", clear_on_submit=True):
    col_a, col_b, col_c = st.columns(3)
    with col_a:
        tipo = st.selectbox("Tipo", ["Income", "Expense"])
    with col_b:
        desc = st.text_input("Descrição")
    with col_c:
        valor = st.number_input("Valor", min_value=0.0, format="%.2f")
    
    submit = st.form_submit_button("Adicionar Transação")

    if submit:
        if desc:
            data.append([tipo.lower(), desc, valor])
            save_data(data)
            st.success("Adicionado com sucesso!")
            st.rerun() # Atualiza a página para mostrar a nova transação
        else:
            st.warning("Por favor, insira uma descrição.")

# Saldo e Histórico ---
st.divider()

# Cálculo do saldo
saldo = sum(v if t == "income" else -v for t, _, v in data)
st.metric("Saldo Atual", f"R$ {saldo:.2f}")

st.subheader("Histórico de Transações")

if not data:
    st.info("Nenhuma transação registrada.")
else:
    # Cabeçalho da tabela
    c1, c2, c3 = st.columns([0.4, 0.3, 0.3])
    c1.write("**Transação**")
    c2.write("**Valor**")
    c3.write("**Ação**")

    # Lista e Botão de Remover
    for i, (tipo, desc, valor) in enumerate(data):
        col1, col2, col3 = st.columns([0.4, 0.3, 0.3])
        
        col1.write(f"{tipo.capitalize()}: {desc}")
        col2.write(f"R$ {valor:.2f}")
        
        # Botão remover
        if col3.button("Remover", key=f"del_{i}"):
            data.pop(i)
            save_data(data)
            st.rerun()

def add_transaction(statement):
    trans_type = input("Enter type (income/ expense): ").strip().lower()
    description = input("Enter description: ")
    
    try:
        value = float(input("Enter value: "))
        
        if trans_type in ["income", "expense"]:
            statement.append([trans_type, description, value])
            print(f"{trans_type.capitalize()} added successfully!\n")
        else:
            print("Invalid type! Please enter 'income' or 'expense'.\n")
    except ValueError:
        print("Invalid value! Please enter a number.\n")

def remove_transaction(statement):
    # Primeiro mostramos a lista para o usuário escolher
    show_statement(statement)
    
    if not statement:
        return

    try:
        choice = int(input("Digite o número da transação que deseja remover: "))
        
        # Verifica se o número está dentro da lista
        if 1 <= choice <= len(statement):
            # removemos usando o índice (choice - 1 porque listas começam em 0)
            removed = statement.pop(choice - 1)
            save_data(statement) # Salva a alteração no arquivo
            print(f"\nTransação '{removed[1]}' removida com sucesso!\n")
        else:
            print("Número inválido. Tente novamente.\n")
            
    except ValueError:
        print("Por favor, digite um número válido.\n")

def show_statement(statement):
    if not statement:
        print("No transactions recorded.\n")
        return

    print("\n===== Statement =====")
    # enumerate adiciona um contador começando em 1
    for i, (trans_type, description, value) in enumerate(statement, 1):
        print(f"{i}. {trans_type.capitalize()}: {description} - $ {value:.2f}")
    print("=====================\n")

def display_balance(statement):
    balance = 0
    for transaction in statement:
        trans_type, _, value = transaction
        if trans_type == "income":
            balance += value
        elif trans_type == "expense":
            balance -= value

    print(f"\nCurrent Balance: $ {balance:.2f}\n")
    