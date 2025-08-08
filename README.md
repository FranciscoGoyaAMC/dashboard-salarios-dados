# 📊 Dashboard de Salários na Área de Dados

Este projeto foi desenvolvido como parte da **Imersão de Dados com Python** da [Alura](https://www.alura.com.br/). O objetivo foi criar um dashboard interativo para explorar dados salariais de profissionais da área de dados ao redor do mundo.

---

## 🚀 Tecnologias Utilizadas

- **Python**
- **Pandas**
- **Streamlit**
- **Plotly**
- **PyCountry**

---

## 📌 Funcionalidades

O dashboard permite a análise interativa dos salários com base em diversos filtros:

- **Ano**
- **Senioridade**
- **Tipo de Contrato**
- **Tipo de Trabalho** (Remoto, Híbrido, Presencial) ✅ *Filtro extra*
- **Tamanho da Empresa**
- **País da Empresa (ISO3)** ✅ *Filtro extra*

A partir dos filtros aplicados, o dashboard exibe:

- Salário **médio**, **mediano**, **mínimo** e **máximo**
- Total de registros filtrados
- Cargo mais frequente
- Gráficos:
  - **Top 10 cargos** por salário médio
  - **Distribuição de salários**
  - **Proporção dos tipos de trabalho**
  - **Mapa de salários de Data Scientists por país**

---

## 💾 Como Rodar o Projeto

1. Clone o repositório:
   ```bash
   git clone https://github.com/FranciscoGoyaAMC/dashboard-salarios-dados.git
   ```

2. Navegue até o diretório do projeto:
   ```bash
   cd dashboard-salarios-dados
   ```

3. Crie e ative um ambiente virtual:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Linux/macOS
   .venv\Scripts\activate     # Windows
   ```

4. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

5. Execute o app Streamlit:
   ```bash
   streamlit run app.py
   ```

---

## 📁 Dados

O arquivo utilizado no projeto é:

- `dados-imersao-final.csv`: base de dados fornecida pela Alura durante a Imersão.

---

## 📝 Observações

- Foi feita a conversão de siglas de país no formato **ISO2 → ISO3** com a biblioteca `pycountry`, possibilitando visualizações no mapa.
- Os dados foram tratados para lidar com registros inválidos ou ausentes.

---

## 👨‍💻 Autor

Francisco Goya  
Estudante de Análise e Desenvolvimento de Sistemas | Python, SQL, Java  
[LinkedIn](https://www.linkedin.com/in/francisco-goya-de-almeida-martins-costa-0a8ab9327/) • [GitHub](https://github.com/FranciscoGoyaAMC)

---

## 📚 Créditos

Projeto desenvolvido durante a Imersão Dados com Python da [Alura](https://www.alura.com.br/).
