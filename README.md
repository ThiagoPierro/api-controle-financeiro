# 💰 API Controle Financeiro

API REST desenvolvida com **Python**, **Flask** e **MySQL** para controle de finanças pessoais. Permite registrar transações financeiras e consultar o saldo consolidado.

---

## 🚀 Tecnologias

- Python 3
- Flask
- MySQL
- mysql-connector-python
- python-dotenv

---

## ⚙️ Como rodar o projeto

### Pré-requisitos
- Python 3 instalado
- MySQL instalado e rodando

### Passo a passo

**1. Clone o repositório**
git clone https://github.com/ThiagoPierro/api-controle-financeiro.git
cd api-controle-financeiro

**2. Crie e ative o ambiente virtual**
python -m venv venv
venv\Scripts\activate

**3. Instale as dependências**
pip install -r requirements.txt

**4. Configure as variáveis de ambiente**
Copie o .env.exemplo para .env e preencha com suas credenciais do MySQL.

**5. Crie o banco de dados**
Execute o schema.sql no seu MySQL Workbench ou via terminal:
mysql -u root -p < schema.sql

**6. Rode a aplicação**
python app.py

A API estará disponível em http://127.0.0.1:5000

---

## 📌 Endpoints

### GET /saldo
Retorna entradas, saídas e saldo final.

### GET /transacoes
Lista todas as transações.

### POST /transacoes
Cadastra uma nova transação.
Body: { "descricao": "Mercado", "valor": 250.00, "tipo": "saida" }

