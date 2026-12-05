
from fastmcp import FastMCP

from retriever import load_vector_store
from recon_agent import ask_recon
import logging

logging.basicConfig(level=logging.INFO)

# Create MCP server
mcp = FastMCP("Recon")


# Load Northwind knowledge base
logging.info("Loading Northwind vector store...")

index, chunks = load_vector_store()

logging.info("Recon knowledge base loaded!")


# Expose Recon as an MCP tool
@mcp.tool()
def ask_recon_tool(question: str) -> dict:
    """
    Ask Recon a question about Northwind company policies.

    Recon retrieves relevant company policies, generates an answer,
    checks it against known guardrails, and returns guidance.
    """

    if not question.strip():
        return {
            "error": "Question cannot be empty."
        }

    result = ask_recon(
        question,
        index,
        chunks
    )

    return result


if __name__ == "__main__":
    mcp.run()
