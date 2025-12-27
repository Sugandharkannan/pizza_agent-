# How to Access the MCP Server

## ❌ DON'T USE THIS:
```
http://0.0.0.0:3333/
```
**Why**: `0.0.0.0` is a bind address (tells server to listen on all network interfaces), NOT a URL you can access in a browser.

## ✅ USE THESE INSTEAD:

### Option 1: Interactive API Documentation (BEST)
```
http://localhost:3333/docs
```
This shows all endpoints and lets you test them interactively.

### Option 2: Alternative API Docs
```
http://localhost:3333/redoc
```

### Option 3: Health Check
```
http://localhost:3333/health
```

### Option 4: List MCP Tools
```
http://localhost:3333/mcp/tools
```

## 🔍 Quick Test

1. Open your browser
2. Go to: `http://localhost:3333/docs`
3. You should see the FastAPI interactive documentation

## 📝 Why This Happens

- `0.0.0.0` in server code = "listen on all network interfaces"
- `localhost` or `127.0.0.1` = actual address to access the server
- Both point to your local machine, but browsers can't use `0.0.0.0`

## 🛠️ If Server Isn't Running

Start it with:
```bash
cd mcp_server
python server.py
```

Then use `http://localhost:3333/docs` in your browser.


