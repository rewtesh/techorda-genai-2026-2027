"""Small MCP stdio server using newline-delimited JSON-RPC 2.0."""
import json
import sys


def serve(name, tool_name, description, properties, required, handler):
    for line in sys.stdin:
        request = {}
        try:
            request = json.loads(line)
            method = request.get("method")
            request_id = request.get("id")
            if method == "initialize":
                result = {"protocolVersion": "2025-03-26", "capabilities": {"tools": {}}, "serverInfo": {"name": name, "version": "1.0.0"}}
            elif method == "tools/list":
                result = {"tools": [{"name": tool_name, "description": description,
                    "inputSchema": {"type": "object", "properties": properties, "required": required}}]}
            elif method == "tools/call":
                if request.get("params", {}).get("name") != tool_name:
                    raise ValueError("Unknown tool")
                data = handler(**request.get("params", {}).get("arguments", {}))
                result = {"content": [{"type": "text", "text": json.dumps(data, ensure_ascii=False)}], "isError": False}
            elif method == "notifications/initialized":
                continue
            else:
                raise ValueError("Unsupported method: " + str(method))
            if request_id is not None:
                print(json.dumps({"jsonrpc": "2.0", "id": request_id, "result": result}), flush=True)
        except Exception as exc:
            if request.get("id") is not None:
                print(json.dumps({"jsonrpc": "2.0", "id": request["id"], "error": {"code": -32000, "message": str(exc)}}), flush=True)
