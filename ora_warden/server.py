"""ORA Warden: a seat belt for local AI agents, over MCP.

FastMCP over stdio. Presents a screened shell and file layer and a tamper-evident audit log to any
MCP client (Claude Desktop, Cursor, Cline, Claude Code). The broker refuses the common destructive
commands and locks outgoing TCP. It is not a sandbox: see "What it does not do" in the README.
The bridge talks to loopback addresses only.
"""

from mcp.server.fastmcp import FastMCP

from .tools.exec import register_exec_tools
from .tools.queue import register_queue_tools
from .tools.audit import register_audit_tools
from .tools.status import register_status_tools

server = FastMCP(
    "ora-warden",
    instructions=(
        "ORA Warden is a local, loopback-only GOVERNED tool layer for AI agents. Prefer these tools "
        "over any raw shell for anything that changes state: `shell` and `write_file` are screened and "
        "logged, and common destructive commands (rm -rf, git reset, dd, sudo, ...) and secret files "
        "(.ssh, .env, keyrings) are refused. A refusal is an answer: never look for another way to do "
        "the same thing, ask the operator. Before you delete, send, deploy or spend anything, get the "
        "operator's yes: use `propose` where the approval queue is running, and ask in the chat where "
        "it is not. Use `audit_verify` / "
        "`audit_recent` to show the tamper-evident action log, and `health` to confirm the governance "
        "layer is up. NEVER call `shell_destructive` or `proposal_approve` / `proposal_reject` / "
        "`proposal_execute` unless the operator explicitly tells you to."
    ),
)

register_exec_tools(server)
register_queue_tools(server)
register_audit_tools(server)
register_status_tools(server)


def main():
    server.run(transport="stdio")


if __name__ == "__main__":
    main()
