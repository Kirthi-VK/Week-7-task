from tools.github_tools import get_repo_info

class MCPClient:

    def call_tool(self, tool_name, args):

        if tool_name == "github_repo":

            return get_repo_info(args)

        raise Exception("Unknown tool")