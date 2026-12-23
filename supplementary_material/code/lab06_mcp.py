import json, sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE attendance (sid TEXT PRIMARY KEY, pct INT)")
conn.execute("INSERT INTO attendance VALUES ('22CS101', 84), ('22CS102', 68)")

def mcp_server(req: dict) -> dict:
    m, rid = req.get("method"), req.get("id")
    if m == "tools/list":
        return {"jsonrpc": "2.0", "id": rid, "result": [{"name": "check_attendance", "args": ["sid"]}]}
    if m == "resources/read" and req["params"]["uri"] == "campus://rules":
        return {"jsonrpc": "2.0", "id": rid, "result": "75% attendance required for end-semester exams."}
    if m == "tools/call" and req["params"]["name"] == "check_attendance":
        sid = req["params"]["arguments"]["sid"]
        row = conn.execute("SELECT pct FROM attendance WHERE sid = ?", (sid,)).fetchone()
        return {"jsonrpc": "2.0", "id": rid, "result": {"sid": sid, "pct": row[0] if row else None}}
    return {"jsonrpc": "2.0", "id": rid, "error": "Unsupported request"}

if __name__ == "__main__":
    print(json.dumps(mcp_server({"jsonrpc": "2.0", "id": 1, "method": "tools/list"})))
    print(json.dumps(mcp_server({"jsonrpc": "2.0", "id": 2, "method": "tools/call",
                                 "params": {"name": "check_attendance", "arguments": {"sid": "22CS101"}}})))
