# Server Access URLs

## ✅ Correct URLs to Use

The server is running on port 3333. Use these URLs in your browser:

### Main Endpoints:

1. **API Documentation (Swagger UI)**
   ```
   http://localhost:3333/docs
   ```
   or
   ```
   http://127.0.0.1:3333/docs
   ```

2. **Health Check**
   ```
   http://localhost:3333/health
   ```

3. **List MCP Tools**
   ```
   http://localhost:3333/mcp/tools
   ```

4. **MCP Tool Call** (POST request - use Postman/curl or the docs page)
   ```
   POST http://localhost:3333/mcp/call
   ```

5. **Legacy REST Endpoints**
   ```
   GET  http://localhost:3333/tools/menu
   POST http://localhost:3333/tools/order
   GET  http://localhost:3333/tools/tracking/{order_id}
   ```

## ❌ Don't Use

- `http://0.0.0.0:3333` - This won't work! `0.0.0.0` is a bind address, not a URL.

## 🔍 Quick Test

Open in your browser:
```
http://localhost:3333/docs
```

This will show you the interactive API documentation where you can test all endpoints!

