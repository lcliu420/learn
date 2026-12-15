import os
from dotenv import load_dotenv
from tavily import TavilyClient
from typing import Dict, Any

# 加载 .env 文件中的环境变量
load_dotenv()


# ==================================================
# 1. 定义 Tavily 网页搜索工具
# ==================================================

def search(query: str) -> str:
    """
    一个基于 Tavily API 的网页搜索工具。
    接收搜索问题，返回整理后的搜索结果。
    """
    print(f"🔍 正在执行 [Tavily] 网页搜索: {query}")

    try:
        # 获取 API Key
        api_key = os.getenv("TAVILY_API_KEY")

        if not api_key:
            return "错误：TAVILY_API_KEY 未在 .env 文件中配置。"

        # 创建 Tavily 客户端
        client = TavilyClient(api_key=api_key)

        # 调用 Tavily API 进行搜索
        response = client.search(
            query=query,
            search_depth="basic",
            max_results=3
        )

        # 获取搜索结果列表
        results = response.get("results", [])

        if not results:
            return f"对不起，没有找到关于 '{query}' 的信息。"

        # 对搜索结果进行整理
        snippets = []

        for i, result in enumerate(results):

            title = result.get("title", "")
            content = result.get("content", "")
            url = result.get("url", "")

            snippet = (
                f"[{i + 1}] {title}\n"
                f"内容: {content}\n"
                f"来源: {url}"
            )

            snippets.append(snippet)

        # 将多个搜索结果合并为一个字符串
        return "\n\n".join(snippets)

    except Exception as e:
        return f"搜索时发生错误: {e}"


# ==================================================
# 2. 定义工具执行器
# ==================================================

class ToolExecutor:
    """
    一个工具执行器，负责管理和执行工具。
    """

    def __init__(self):

        # 初始化工具字典
        self.tools: Dict[str, Dict[str, Any]] = {}

    def registerTool(self, name: str, description: str, func: callable):
        """
        向工具箱中注册一个新工具。
        """

        if name in self.tools:
            print(f"警告：工具 '{name}' 已存在，将被覆盖。")

        self.tools[name] = {
            "description": description,
            "func": func
        }

        print(f"工具 '{name}' 已注册。")

    def getTool(self, name: str) -> callable:
        """
        根据名称获取一个工具的执行函数。
        """

        return self.tools.get(name, {}).get("func")

    def getAvailableTools(self) -> str:
        """
        获取所有可用工具的格式化描述字符串。
        """

        descriptions = []

        for name, info in self.tools.items():
            descriptions.append(
                f"- {name}: {info['description']}"
            )

        return "\n".join(descriptions)


# ==================================================
# 3. 工具初始化与使用示例
# ==================================================

if __name__ == '__main__':

    # 初始化工具执行器
    toolExecutor = ToolExecutor()

    # 注册 Tavily 搜索工具
    search_description = (
        "一个网页搜索引擎。当你需要回答关于时事、"
        "事实以及在你的知识库中找不到的信息时，应使用此工具。"
    )

    toolExecutor.registerTool(
        "Search",
        search_description,
        search
    )

    # 打印可用工具
    print("\n--- 可用的工具 ---")
    print(toolExecutor.getAvailableTools())

    # 模拟智能体调用工具
    tool_name = "Search"
    tool_input = "力量训练是啥"

    print(f"\n--- 执行 Action: {tool_name}[{tool_input}] ---")

    # 根据工具名称获取对应函数
    tool_function = toolExecutor.getTool(tool_name)

    # 执行工具
    if tool_function:

        observation = tool_function(tool_input)

        print("--- 观察 (Observation) ---")
        print(observation)

    else:

        print(f"错误：未找到名为 '{tool_name}' 的工具。")