import argparse
import getpass
import os
import sys
from importlib import metadata
from pathlib import Path

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_community.agent_toolkits.file_management.toolkit import FileManagementToolkit
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.checkpoint.memory import InMemorySaver

from docugenie.mock_confluence import MockConfluenceTool
from docugenie.scanner import ProjectScanner

LLM_ROOT_DIR = "llm"
SYSTEM_PROMPT = """
You are an agent designed to create developer-friendly API documentation.
"""


class DocuGenie:
    def __init__(self, llm_root_dir: str, scanner: ProjectScanner):
        self.llm_root_dir = llm_root_dir
        self.scanner = scanner

        print("=" * 60)
        print("🤖 Initializing Documentation Agent ...")
        print("=" * 60)

        if "GOOGLE_API_KEY" not in os.environ:
            os.environ["GOOGLE_API_KEY"] = getpass.getpass("Enter your Google AI API key: ")

        # Tools setup
        tools = self._get_tools()
        print("=" * 60)
        print("🛠️  Available tools:\n")
        for _tool in tools:
            print(f"🔧 {_tool.name}: {_tool.description}\n")
        print("=" * 60)

        # Initialize model
        model = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            temperature=0,
            max_tokens=None,
            timeout=None,
            max_retries=7,
        )
        model = model.bind_tools(tools)

        # Set up memory
        checkpointer = InMemorySaver()

        # Create agent
        self.agent = create_agent(model=model, system_prompt=SYSTEM_PROMPT, tools=tools, checkpointer=checkpointer)

        print("=" * 60)
        print("✅ Agent initialized")
        print(f"\nIntermediate documentation files will be generated in '{self.llm_root_dir}'\n")
        print("=" * 60)

    def _get_tools(self) -> list:
        confluence_tool = MockConfluenceTool()
        toolkit = FileManagementToolkit(root_dir=self.llm_root_dir, selected_tools=["read_file", "write_file"])
        tools = toolkit.get_tools()
        tools.append(tool(confluence_tool.create_or_update_page))
        return tools

    def run(self, use_openapi: bool = False):
        print("=" * 60)
        print("🤖 Documentation Agent Started")
        print("=" * 60)

        # Scan project directory
        project_context = self.scanner.scan()

        print("=" * 60)
        print("🔄 Generating Project Documentation...")
        print("=" * 60)

        # Agent prompt
        user_prompts: list = [
            f"""Analyze this Python backend project and generate detailed documentation,
        create or update a Confluence page with the documentation.
        Also write the documentation to a markdown file named as the project name.

        Project Code:
        {project_context}
        """
        ]

        if use_openapi:
            print("🌐 Using OpenAPI to create the documentation")
            user_prompts = [
                f"""Analyze this Python backend project and
            generate the OpenAPI spacification, write this to a file named as openapi.yaml.

            Project Code:
            {project_context}
            """
            ]

            user_prompts.append("""Use the generated openapi.yml file to create a complete and
            comprehensive documentation for the project, write the documentation to a markdown file named as the project name.
            """)
            user_prompts.append("""create or update a Confluence page with the generated documentation""")

        # Invoque agent
        config = {"configurable": {"thread_id": "1"}}
        for user_prompt in user_prompts:
            inputs = {"messages": [HumanMessage(content=user_prompt)]}
            for step in self.agent.stream(
                inputs,
                config=config,
                stream_mode="values",
            ):
                step["messages"][-1].pretty_print()


def parse_cli_args():
    version = metadata.version("docugenie")
    cmdline_parser = argparse.ArgumentParser(
        description="Agent to generate/update documentation in Confluence of a given project."
    )
    cmdline_parser.add_argument("--project-dir", required=True, help="Project directory")
    cmdline_parser.add_argument(
        "--use-openapi",
        action="store_true",
        help="Generate OpenAPI specification and use it to generate the documentation",
    )
    cmdline_parser.add_argument("-v", "--version", action="version", version=version, help="Print version")
    return cmdline_parser.parse_args(sys.argv[1:])


def main():
    args = parse_cli_args()

    llm_root_dir = Path(__file__).parent.parent.parent / LLM_ROOT_DIR
    llm_root_dir.mkdir(exist_ok=True, parents=True)

    doc_agent = DocuGenie(str(llm_root_dir), ProjectScanner(args.project_dir))
    doc_agent.run(args.use_openapi)


if __name__ == "__main__":
    main()
