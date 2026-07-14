from langchain_openai import ChatOpenAI
from core.config import settings

# 工厂类
class LLMFactory:
    # 单例实例
    _instance: ChatOpenAI | None = None

    @classmethod  # 添加类方法装饰器
    def get_llm(self):
        if self._instance is None:
            # 创建 ChatOpenAI 实例
            self._instance = ChatOpenAI(
                model=settings.LLM_MODEL,
                temperature=settings.LLM_TEMPERATURE,
                api_key=settings.OPENAI_API_KEY,
                base_url=settings.OPENAI_BASE_URL,
            )

        return self._instance

if __name__ == '__main__':
    model = LLMFactory.get_llm()
    # 测试
    response = model.invoke("你好")
    print(response)