
import asyncio
import base64
import json
import os
import re

from dotenv import load_dotenv
from groq import Groq, APIError

from src.client.tool_executor import MCPToolExecutor


load_dotenv()


class MCPAgent:

    def __init__(self):

        self.api_key = os.getenv("GROQ_API_KEY")

        if not self.api_key:
            raise ValueError("GROQ_API_KEY not found in .env")

        self.llm = Groq(api_key=self.api_key)

        self.model = "openai/gpt-oss-120b"

        self.executor = MCPToolExecutor()

        self.conversation_history = []

        self.max_history = 20
        self.max_iterations = 5

        self.initialized = False

        self.github_username = "manukrishna804"
        self.github_repo = "agentic-ai-sprint"

        self.allowed_tools = [
            "greet_user",
            "add_task",
            "get_all_tasks",
            "get_pending_tasks",
            "search_tasks",
            "get_productivity_stats",
            "get_me",
            "search_repositories",
            "get_file_contents"
        ]

    # ==================================================
    # INITIALIZATION
    # ==================================================

    async def initialize(self):

        if self.initialized:
            return

        print("Initializing MCP Agent...")

        await self.executor.discover_tools()

        self.initialized = True

        print("MCP Agent initialized successfully.")

    # ==================================================
    # CONVERSATION MEMORY
    # ==================================================

    def manage_conversation_memory(self):

        if len(self.conversation_history) > self.max_history:

            self.conversation_history = (
                self.conversation_history[-self.max_history:]
            )

    # ==================================================
    # AVAILABLE TOOLS
    # ==================================================

    def get_available_tools(self):

        available_tools = []

        for tool_name, tool_info in self.executor.tool_registry.items():

            if tool_name not in self.allowed_tools:
                continue

            available_tools.append({
                "name": tool_name,
                "description": tool_info.get("description", ""),
                "input_schema": tool_info.get("input_schema", {})
            })

        return available_tools

    # ==================================================
    # GROQ RESPONSE EXTRACTION
    # ==================================================

    def get_completion_text(self, response):

        if not response or not response.choices:
            return ""

        message = response.choices[0].message

        content = message.content

        if isinstance(content, str):
            return content.strip()

        if isinstance(content, list):

            text_parts = []

            for item in content:

                if isinstance(item, dict):

                    if item.get("type") == "text":
                        text_parts.append(item.get("text", ""))

                elif hasattr(item, "text"):

                    text_parts.append(item.text)

            return "\n".join(text_parts).strip()

        return ""

    # ==================================================
    # JSON PARSER
    # ==================================================

    def parse_llm_response(self, response):

        if not response or not response.strip():
            raise ValueError("Empty response received from Groq.")

        response = response.strip()

        response = re.sub(
            r"^```(?:json)?\s*",
            "",
            response,
            flags=re.IGNORECASE
        )

        response = re.sub(r"\s*```$", "", response)

        try:

            data = json.loads(response)

            if isinstance(data, dict):
                return data

        except json.JSONDecodeError:
            pass

        start = response.find("{")
        end = response.rfind("}")

        if start != -1 and end > start:

            json_text = response[start:end + 1]

            try:

                data = json.loads(json_text)

                if isinstance(data, dict):
                    return data

            except json.JSONDecodeError:
                pass

        raise ValueError(
            f"Could not extract JSON: {response[:300]}"
        )

    # ==================================================
    # GITHUB ARGUMENT VALIDATION
    # ==================================================

    def validate_github_arguments(self, tool_name, arguments):

        arguments = arguments.copy()

        if tool_name == "search_repositories":

            arguments["query"] = (
                f"repo:{self.github_username}/{self.github_repo}"
            )

        elif tool_name == "get_file_contents":

            arguments["owner"] = self.github_username
            arguments["repo"] = self.github_repo

            # Keep the path selected by the LLM.
            # Example:
            # day-17-custom-mcp-server/README.md

        return arguments

    # ==================================================
    # TOOL RESULT EXTRACTION
    # ==================================================

    def extract_tool_result(self, result):

        if result is None:
            return "Tool returned no result."

        # Check MCP error status
        is_error = (
            getattr(result, "isError", False)
            or getattr(result, "is_error", False)
        )

        if is_error:
            return (
                "MCP tool returned an error: "
                + str(getattr(result, "content", result))
            )

        extracted = []

        # Handle MCP CallToolResult content
        content_items = getattr(result, "content", None)

        if not content_items:
            return str(result)

        for item in content_items:

            # ------------------------------------------
            # 1. Normal TextContent
            # ------------------------------------------

            if hasattr(item, "text") and item.text:

                text = item.text

                # Check for base64-encoded file JSON
                try:

                    data = json.loads(text)

                    if isinstance(data, dict):

                        if (
                            data.get("type") == "file"
                            and data.get("content")
                        ):

                            decoded = base64.b64decode(
                                data["content"]
                            ).decode(
                                "utf-8",
                                errors="replace"
                            )

                            extracted.append(decoded)
                            continue

                except (
                    json.JSONDecodeError,
                    ValueError,
                    TypeError
                ):
                    pass

                extracted.append(text)

            # ------------------------------------------
            # 2. EmbeddedResource
            # ------------------------------------------

            elif hasattr(item, "resource"):

                resource = item.resource

                # Actual GitHub file content is here.
                if (
                    hasattr(resource, "text")
                    and resource.text
                ):

                    extracted.append(resource.text)

                # Handle binary resource content if present.
                elif (
                    hasattr(resource, "blob")
                    and resource.blob
                ):

                    try:

                        decoded = base64.b64decode(
                            resource.blob
                        ).decode(
                            "utf-8",
                            errors="replace"
                        )

                        extracted.append(decoded)

                    except Exception:

                        extracted.append(str(resource.blob))

            else:

                extracted.append(str(item))

        return "\n\n".join(extracted) if extracted else (
            "Tool executed, but no readable content was returned."
        )

    # ==================================================
    # SYSTEM PROMPT
    # ==================================================

    def build_system_prompt(self, available_tools):

        tool_catalogue = json.dumps(
            available_tools,
            indent=2,
            default=str
        )

        return f"""
You are an intelligent MCP-powered AI assistant.

You have access to two MCP servers:

1. Productivity MCP Server
2. GitHub MCP Server

AVAILABLE TOOLS:

{tool_catalogue}

GITHUB REPOSITORY RESTRICTION:

Owner: {self.github_username}
Repository: {self.github_repo}

You can access only this repository.

GITHUB FILE RETRIEVAL:

When the user asks for a file inside a folder, use its complete
relative path.

Example:

User:
Show README inside day-17-custom-mcp-server.

Tool:
get_file_contents

Arguments:
{{
    "path": "day-17-custom-mcp-server/README.md"
}}

TOOL SELECTION RULES:

1. Understand the user's request.
2. Select the appropriate MCP tool.
3. Provide valid tool arguments.
4. Use multiple tools only when necessary.
5. Never invent tool results.
6. Never claim an operation succeeded without confirmation.
7. Use only the available tools.
8. When a tool result already answers the request, stop selecting tools.
9. Do not return file contents as a tool-selection response.

STRICT RESPONSE FORMAT:

Return only a valid JSON object.

For tool execution:

{{
    "tool": "tool_name",
    "arguments": {{
        "argument_name": "value"
    }}
}}

When no additional tool is required:

{{
    "tool": "none",
    "arguments": {{}}
}}

Do not include Markdown or explanations outside JSON.
"""

    # ==================================================
    # TOOL SELECTION
    # ==================================================

    def select_tool(self, messages):

        response = self.llm.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=0
        )

        content = self.get_completion_text(response)

        if not content:

            print("Groq returned an empty tool-selection response.")

            return {
                "tool": "none",
                "arguments": {},
                "fallback_response": None
            }

        try:

            decision = self.parse_llm_response(content)

            return decision

        except ValueError:

            print(
                "Groq returned normal text instead of JSON. "
                "Switching to final response handling."
            )

            return {
                "tool": "none",
                "arguments": {},
                "fallback_response": content
            }

    # ==================================================
    # TOOL EXECUTION
    # ==================================================

    async def execute_tool(self, tool_name, arguments):

        if tool_name not in self.allowed_tools:

            return f"Tool '{tool_name}' is not allowed."

        if tool_name in [
            "search_repositories",
            "get_file_contents"
        ]:

            arguments = self.validate_github_arguments(
                tool_name,
                arguments
            )

        try:

            print(f"\nExecuting tool: {tool_name}")
            print(f"Arguments: {arguments}")

            result = await self.executor.execute_tool(
                tool_name,
                arguments
            )

            return self.extract_tool_result(result)

        except Exception as error:

            return f"Tool execution failed: {str(error)}"

    # ==================================================
    # FINAL RESPONSE GENERATION
    # ==================================================

    def generate_final_response(self, user_query, tool_results):

        messages = [
            {
                "role": "system",
                "content": """
You are a helpful AI assistant powered by MCP tools.

Answer the user's question using the actual tool execution results.

Rules:

1. Be clear and conversational.
2. Never invent information.
3. If information is unavailable, say so.
4. Summarize long results where appropriate.
5. If a README was retrieved, explain its actual contents.
6. Preserve important technical details.
7. Do not claim that a file was retrieved if the tool failed.
8. Do not confuse a successful download message with file contents.
9. Use the actual README text when explaining a project.
"""
            },
            {
                "role": "user",
                "content": f"""
USER REQUEST:

{user_query}

ACTUAL MCP TOOL RESULTS:

{json.dumps(tool_results, indent=2, default=str)}

Provide the final answer based on these results.
"""
            }
        ]

        response = self.llm.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=0.3
        )

        final_text = self.get_completion_text(response)

        if not final_text:

            return self.format_tool_results(tool_results)

        return final_text

    # ==================================================
    # FALLBACK RESPONSE
    # ==================================================

    def format_tool_results(self, tool_results):

        if not tool_results:
            return "I couldn't retrieve any information."

        output = []

        for item in tool_results:

            output.append(
                f"Tool: {item['tool']}\n"
                f"Result:\n{item['result']}"
            )

        return "\n\n".join(output)

    # ==================================================
    # MAIN AGENT EXECUTION
    # ==================================================

    async def run(self, user_query):

        try:

            if not self.initialized:
                await self.initialize()

            self.conversation_history.append({
                "role": "user",
                "content": user_query
            })

            self.manage_conversation_memory()

            available_tools = self.get_available_tools()

            system_prompt = self.build_system_prompt(
                available_tools
            )

            messages = [
                {
                    "role": "system",
                    "content": system_prompt
                }
            ]

            messages.extend(self.conversation_history)

            tool_results = []

            for iteration in range(self.max_iterations):

                decision = self.select_tool(messages)

                # Handle normal text instead of JSON
                if decision.get("fallback_response"):

                    if tool_results:
                        break

                    response_text = decision["fallback_response"]

                    self.conversation_history.append({
                        "role": "assistant",
                        "content": response_text
                    })

                    self.manage_conversation_memory()

                    return response_text

                tool_name = decision.get("tool", "none")

                arguments = decision.get("arguments", {})

                if tool_name == "none":
                    break

                if not isinstance(arguments, dict):

                    tool_output = "Invalid tool arguments."

                elif tool_name not in self.allowed_tools:

                    tool_output = (
                        f"Tool '{tool_name}' is not available."
                    )

                else:

                    tool_output = await self.execute_tool(
                        tool_name,
                        arguments
                    )

                tool_results.append({
                    "tool": tool_name,
                    "result": tool_output
                })

                # Add tool execution result to LLM context
                messages.append({
                    "role": "assistant",
                    "content": json.dumps(decision)
                })

                messages.append({
                    "role": "user",
                    "content": (
                        f"Tool execution result for {tool_name}:\n"
                        f"{tool_output}\n\n"
                        "If the user's request is already answered, "
                        "return tool none. Otherwise select another "
                        "appropriate tool. Return only JSON."
                    )
                })

            # Generate final response
            final_response = self.generate_final_response(
                user_query,
                tool_results
            )

            self.conversation_history.append({
                "role": "assistant",
                "content": final_response
            })

            self.manage_conversation_memory()

            return final_response

        except APIError as error:

            print(f"Groq API Error: {error}")

            return f"Groq API Error: {error}"

        except Exception as error:

            print(f"Agent Error: {error}")

            return f"Agent Error: {error}"

    # ==================================================
    # CLEANUP
    # ==================================================

    async def close(self):

        # MCPToolExecutor opens and closes sessions
        # independently inside each operation.

        self.initialized = False


# ======================================================
# TERMINAL TESTING
# ======================================================

async def main():

    agent = MCPAgent()

    try:

        await agent.initialize()

        print("\nMCP AI Assistant is ready!")
        print("Type 'exit' to quit.\n")

        while True:

            user_query = input("You: ")

            if user_query.lower() in ["exit", "quit"]:

                print("Goodbye!")
                break

            response = await agent.run(user_query)

            print("\nAssistant:", response)
            print()

    finally:

        await agent.close()


if __name__ == "__main__":

    asyncio.run(main())
