import json, os
from dotenv import load_dotenv
from openai import OpenAI
from src.metrics import *

load_dotenv()

TOOLS = [
{"type":"function","function":{"name":"get_sales_overview","description":"Receita total, pedidos concluídos, ticket médio e clientes únicos.","parameters":{"type":"object","properties":{},"required":[]}}},
{"type":"function","function":{"name":"get_monthly_revenue","description":"Receita de pedidos concluídos agrupada por mês.","parameters":{"type":"object","properties":{},"required":[]}}},
{"type":"function","function":{"name":"get_revenue_by_category","description":"Receita de pedidos concluídos por categoria, da maior para a menor.","parameters":{"type":"object","properties":{},"required":[]}}},
{"type":"function","function":{"name":"get_revenue_by_city","description":"Receita de pedidos concluídos por cidade, da maior para a menor.","parameters":{"type":"object","properties":{},"required":[]}}},
{"type":"function","function":{"name":"get_top_products","description":"Cinco produtos com maior receita em pedidos concluídos.","parameters":{"type":"object","properties":{},"required":[]}}},
{"type":"function","function":{"name":"get_cancellation_rate","description":"Taxa percentual de cancelamento considerando todos os pedidos.","parameters":{"type":"object","properties":{},"required":[]}}}
]

def run_tool(name, df):
    allowed = {
      "get_sales_overview":lambda:get_overview(df),
      "get_monthly_revenue":lambda:get_monthly_revenue(df).to_dict("records"),
      "get_revenue_by_category":lambda:get_revenue_by_category(df).to_dict("records"),
      "get_revenue_by_city":lambda:get_revenue_by_city(df).to_dict("records"),
      "get_top_products":lambda:get_top_products(df).to_dict("records"),
      "get_cancellation_rate":lambda:{"cancellation_rate_percent":get_cancellation_rate(df)}
    }
    if name not in allowed: raise ValueError("Ferramenta não autorizada.")
    return allowed[name]()

def answer_question(question, df):
    load_dotenv()
    key = os.getenv("OPENROUTER_API_KEY")
    if not key:
        return "Configure OPENROUTER_API_KEY no arquivo .env para ativar o chat. O dashboard funciona sem a chave."
    client = OpenAI(base_url="https://openrouter.ai/api/v1",api_key=key,
        default_headers={"HTTP-Referer":"http://localhost:8501","X-Title":"Data Pilot"})
    model = os.getenv("OPENROUTER_MODEL","openrouter/free")
    messages = [
      {"role":"system","content":"Você é o assistente analítico do Data Pilot. Responda em português. Use as ferramentas para obter números. Nunca invente ou estime métricas. O Python calcula; você explica. Se não houver ferramenta adequada, diga isso."},
      {"role":"user","content":question}
    ]
    try:
        response = client.chat.completions.create(model=model,messages=messages,tools=TOOLS,tool_choice="auto")
        msg = response.choices[0].message
        if not msg.tool_calls: return msg.content or "Não identifiquei uma consulta de dados. Reformule a pergunta."
        messages.append(msg.model_dump(exclude_none=True))
        for call in msg.tool_calls:
            args = json.loads(call.function.arguments or "{}")
            if args: raise ValueError("A ferramenta solicitada não aceita parâmetros.")
            result = run_tool(call.function.name,df)
            messages.append({"role":"tool","tool_call_id":call.id,"name":call.function.name,
                             "content":json.dumps(result,ensure_ascii=False,default=str)})
        final = client.chat.completions.create(model=model,messages=messages)
        return final.choices[0].message.content or "Consulta concluída sem texto de resposta."
    except Exception as exc:
        return f"Falha ao consultar o OpenRouter: {exc}. Verifique a chave, os limites e o suporte do modelo a tool calling."
