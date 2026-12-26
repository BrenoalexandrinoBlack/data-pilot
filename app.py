import streamlit as st
from src.data_processing import load_and_clean_sales
from src.metrics import *
from src.ai_agent import answer_question

st.set_page_config(page_title="Data Pilot", page_icon="🧭", layout="wide")
st.title("🧭 Data Pilot — Painel Inteligente de Vendas")

@st.cache_data
def load_data():
    return load_and_clean_sales("data/sales.csv")

try:
    df = load_data()
except Exception as e:
    st.error(f"Erro ao carregar os dados: {e}")
    st.stop()

page = st.sidebar.radio("Navegação", ["📊 Dashboard", "💬 Converse com os dados"])
st.sidebar.caption("O Python calcula. A IA seleciona ferramentas e explica.")

if page == "📊 Dashboard":
    st.header("Visão geral das vendas")
    categories = ["Todas"] + sorted(df["category"].dropna().unique().tolist())
    category = st.selectbox("Categoria", categories)
    data = df if category == "Todas" else df[df["category"] == category]
    k = get_overview(data)
    a,b,c,d = st.columns(4)
    a.metric("Receita total", f"R$ {k['revenue']:,.2f}")
    b.metric("Pedidos concluídos", k["orders"])
    c.metric("Ticket médio", f"R$ {k['average_ticket']:,.2f}")
    d.metric("Clientes únicos", k["unique_customers"])
    e,f = st.columns(2)
    e.metric("Taxa de cancelamento", f"{get_cancellation_rate(df):.1f}%")
    f.metric("Categorias", data["category"].nunique())
    st.subheader("Receita mensal")
    monthly = get_monthly_revenue(data)
    if not monthly.empty:
        st.line_chart(monthly.set_index("month")["revenue"])
    x,y = st.columns(2)
    with x:
        st.subheader("Receita por categoria")
        cat = get_revenue_by_category(data)
        if not cat.empty: st.bar_chart(cat.set_index("category")["revenue"])
    with y:
        st.subheader("Top 5 cidades")
        city = get_revenue_by_city(data).head(5)
        if not city.empty: st.bar_chart(city.set_index("city")["revenue"])
    st.subheader("Base tratada")
    st.dataframe(data, use_container_width=True, hide_index=True)
    st.caption("Dados sintéticos de demonstração. Substitua data/sales.csv por uma base autorizada.")
else:
    st.header("Converse com seus dados")
    st.write("Ex.: Qual categoria gerou mais receita? Qual foi o ticket médio?")
    if "history" not in st.session_state: st.session_state.history = []
    for m in st.session_state.history:
        with st.chat_message(m["role"]): st.markdown(m["content"])
    q = st.chat_input("Faça uma pergunta sobre as vendas...")
    if q:
        st.session_state.history.append({"role":"user","content":q})
        with st.chat_message("user"): st.markdown(q)
        with st.chat_message("assistant"):
            with st.spinner("Consultando os dados..."): answer = answer_question(q, df)
            st.markdown(answer)
        st.session_state.history.append({"role":"assistant","content":answer})
