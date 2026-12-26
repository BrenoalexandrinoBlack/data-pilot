# 🧭 Data Pilot — Painel Inteligente de Vendas

Aplicação em Python com dashboard de vendas e chat em português integrado ao OpenRouter por tool calling.

**Regra do projeto:** o Python calcula os indicadores; a IA escolhe a ferramenta e explica o resultado, sem inventar números.

## Funcionalidades
- Receita total, pedidos concluídos, ticket médio e clientes únicos.
- Taxa de cancelamento.
- Receita mensal, por categoria e por cidade.
- Cinco produtos com maior receita.
- Filtro por categoria e chat com chamadas de ferramentas.

## Dados
`data/sales.csv` contém dados sintéticos de demonstração, não dados reais de uma empresa. Colunas esperadas: `order_id, order_date, customer_id, product, category, city, quantity, unit_price, status`.

A receita é `quantity * unit_price`. As métricas de vendas consideram apenas pedidos `completed`; a taxa de cancelamento considera todos os pedidos.

## Instalação — Windows
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
Se a ativação no PowerShell for bloqueada, use o Prompt de Comando:
```cmd
.venv\Scripts\activate.bat
```

## Executar
```bash
streamlit run app.py
```
Abra o endereço local mostrado no terminal (normalmente http://localhost:8501).

## Configurar OpenRouter
1. Crie uma chave em https://openrouter.ai/.
2. Copie `.env.example` para `.env`.
3. Preencha `OPENROUTER_API_KEY` e mantenha `OPENROUTER_MODEL=openrouter/free` ou escolha um modelo com suporte a tool calling.
4. Reinicie o app.

O dashboard funciona sem chave. O chat depende da disponibilidade, dos limites e do suporte a chamadas de ferramentas do modelo. Nunca publique `.env`; somente `.env.example` deve ir ao GitHub.

## Ferramentas disponíveis
| Ferramenta | Resultado |
|---|---|
| `get_sales_overview` | Receita, pedidos concluídos, ticket médio e clientes únicos |
| `get_monthly_revenue` | Receita por mês |
| `get_revenue_by_category` | Receita por categoria |
| `get_revenue_by_city` | Receita por cidade |
| `get_top_products` | Cinco produtos com maior receita |
| `get_cancellation_rate` | Taxa de cancelamento |

## Publicar no GitHub
Crie um repositório público chamado `data-pilot`. Na pasta do projeto:
```bash
git init
git add .
git status
git commit -m "feat: create Data Pilot sales analytics app"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/data-pilot.git
git push -u origin main
```
Antes do push, confira que `.env` não está entre os arquivos preparados.

## Próximas melhorias
- Filtro por intervalo de datas.
- Ferramentas com parâmetros de período.
- Testes automatizados.
- Exportação de relatórios.
- Capturas reais do dashboard e do chat na pasta `screenshots/`.

## Tecnologias
Python, Pandas, Streamlit, OpenRouter, OpenAI SDK e Git.
