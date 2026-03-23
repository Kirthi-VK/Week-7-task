from agents.llm import LLM
from protocols.mcp_client import MCPClient

class Writer:

    def __init__(self):
        self.llm = LLM()
        self.mcp = MCPClient()

    def receive(self, message):

        query = message.payload["query"]

        # Detect GitHub repo in query
        if "github.com" in query:

            repo = query.split("github.com/")[-1].strip()

            tool_data = self.mcp.call_tool("github_repo", repo)

            prompt = f"""
            You are an AI software engineer.

            Analyze the following GitHub repository metadata:
            {tool_data}

            Provide:
            1. Project purpose
            2. Tech stack
            3. Possible use cases
            4. Strengths/limitations

            Be concise but informative.
            """

        else:
            prompt = query

        result = self.llm.generate(prompt)

        return {"content": result}