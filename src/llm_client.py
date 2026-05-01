import os
from openai import OpenAI

# 假设环境变量中已配置 OPENAI_API_KEY 或自定义的中转 URL
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY", "your-api-key"),
    base_url=os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
)


def call_llm(system_prompt: str, user_content: str, model: str = "gpt-4-turbo") -> str:
    """通用的 LLM 调用接口"""
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content}
            ],
            temperature=0.2
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"LLM Call Error: {e}")
        return ""
