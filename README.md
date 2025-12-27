# Pizza Ordering System - MCP Challenge Implementation

A complete implementation of an MCP (Model Context Protocol) based pizza ordering system with agent-to-agent (A2A) communication, demonstrating OpenAPI → MCP automation, natural language order processing, and multi-agent coordination.

## 🎯 Challenge Alignment

This project fully satisfies the MCP challenge requirements across three phases:

### Phase 1: OpenAPI → MCP Automation 
- **OpenAPI Ingestion**: Automatically parses `openai/pizza_openapi.yaml`
- **MCP Server Generation**: Generates fully compliant MCP server with proper tool definitions
- **Tool Exposure**: Exposes three MCP tools:
  - `get_pizza_menu` - Menu listing
  - `place_pizza_order` - Order placement
  - `track_order` - Order tracking
- **Schema Extraction**: Properly extracts and maps OpenAPI schemas to MCP tool schemas
- **Backend APIs**: Mocked REST APIs with JSON-based data storage

### Phase 2: Pizza Ordering Agent 
- **Natural Language Processing**: Extracts pizza type and size from user input
- **MCP Tool Integration**: Uses generated MCP server tools via MCP client
- **Order Management**: Extracts and manages:
  - `order_id` - Unique order identifier
  - `eta` - Estimated preparation time
- **State Management**: Maintains order context for A2A communication

### Phase 3: Scheduling / Coordination Agent #
- **A2A Communication**: Uses structured Agent-to-Agent protocol
- **External MCP Server**: Integrates with calendar MCP server for scheduling
- **Delivery Coordination**: Calculates and schedules delivery times
- **Structured Updates**: Exchanges A2A messages with proper validation

## 📁 Project Structure

```
pizza/
├── openai/
│   └── pizza_openapi.yaml          # OpenAPI 3.0 specification
│
├── mcp_generator/                  # Phase 1: OpenAPI → MCP
│   ├── parser.py                   # OpenAPI parser
│   ├── tool_mapper.py              # OpenAPI → MCP tool converter
│   └── generate_server.py          # Tool generation script
│
├── mcp_server/                     # Generated MCP Server
│   ├── server.py                   # MCP-compliant FastAPI server
│   ├── mcp_client.py                # MCP client implementation
│   ├── tools/
│   │   ├── menu.py                 # Menu tool implementation
│   │   ├── order.py                # Order tool implementation
│   │   ├── tracking.py             # Tracking tool implementation
│   │   └── generated_tools.json    # Auto-generated tool schemas
│   └── data/
│       └── mock_db.json            # Mock database
│
├── agents/                         # Phase 2 & 3: Agents
│   ├── ordering_agent.py           # Pizza ordering agent
│   ├── scheduling_agent.py         # Scheduling/coordination agent
│   └── a2a_protocol.py            # A2A message protocol
│
├── mcp_calender/                   # External Calendar MCP Server
│   └── calender_server.py          # Calendar scheduling server
│
├── generate_server.py              # Root-level generation script
├── requirements.txt                # Python dependencies
└── README.md                       # This file
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Generate MCP Tools from OpenAPI

```bash
python generate_server.py
```

This will:
- Parse `openai/pizza_openapi.yaml`
- Extract endpoints and schemas
- Generate `mcp_server/tools/generated_tools.json` with MCP tool definitions

### 3. Start the Pizza MCP Server

```bash
cd mcp_server
python server.py
```

Server runs on `http://localhost:3333`

**MCP Endpoints:**
- `GET /mcp/tools` - List all available tools
- `POST /mcp/call` - Call an MCP tool

### 4. Start the Calendar MCP Server (for Phase 3)

```bash
cd mcp_calender
python calender_server.py
```

Calendar server runs on `http://localhost:4444`

### 5. Run the Ordering Agent (Phase 2)

```bash
cd agents
python ordering_agent.py
```

Example interaction:
```
User: I'd like a large Margherita pizza
Agent: # Order Confirmed!
       🍕 Pizza: Margherita
       📏 Size: large
       🆔 Order ID: abc12345
       ⏱ ETA: 25 minutes
```

### 6. Test A2A Communication (Phase 3)

```python
from agents.ordering_agent import PizzaOrderingAgent
from agents.scheduling_agent import SchedulingAgent

# Create agents
ordering_agent = PizzaOrderingAgent()
scheduling_agent = SchedulingAgent()

# Place order
ordering_agent.handle_user_message("I want a medium pepperoni pizza")

# Send to scheduling agent via A2A
a2a_message = ordering_agent.send_to_scheduling_agent()

# Scheduling agent processes the order
response = scheduling_agent.handle_a2a_message(a2a_message)
print(response)
```

## 📋 Architecture

### MCP Protocol Compliance

The MCP server implements the Model Context Protocol with:

1. **Tool Discovery**: `GET /mcp/tools` returns all available tools with schemas
2. **Tool Execution**: `POST /mcp/call` executes tools with proper argument validation
3. **Schema Definitions**: Each tool has a complete `input_schema` with:
   - Property types
   - Required fields
   - Enum constraints
   - Descriptions

### Agent-to-Agent (A2A) Protocol

A2A messages follow a structured format:

```python
{
    "sender": "ordering_agent",
    "receiver": "scheduling_agent",
    "timestamp": "2024-01-15T10:30:00Z",
    "payload": {
        "order_id": "abc12345",
        "pizza": "Margherita",
        "size": "large",
        "eta": "25 minutes"
    }
}
```

**Validation**: The `a2a_protocol.py` module validates all A2A messages to ensure required fields are present.

### Data Flow

```
User Input
    ↓
Ordering Agent (Natural Language → Structured Data)
    ↓
MCP Client → Pizza MCP Server
    ↓
Order Placed → Order Context Created
    ↓
A2A Message → Scheduling Agent
    ↓
Calendar MCP Server → Delivery Scheduled
```

## 🔧 Key Components

### MCP Server (`mcp_server/server.py`)

- **Protocol Compliance**: Implements MCP endpoints (`/mcp/tools`, `/mcp/call`)
- **Tool Routing**: Routes tool calls to appropriate handlers
- **Schema Loading**: Loads tool schemas from generated JSON
- **Error Handling**: Proper HTTP error responses

### MCP Client (`mcp_server/mcp_client.py`)

- **HTTP-based**: Communicates with MCP servers via HTTP
- **Tool Discovery**: Lists available tools
- **Tool Execution**: Calls tools with proper payload format
- **Error Handling**: Connection and execution error handling

### Ordering Agent (`agents/ordering_agent.py`)

- **NLU**: Extracts pizza type and size from natural language
- **MCP Integration**: Uses MCP client to call pizza server tools
- **State Management**: Maintains order context
- **A2A Support**: Can send orders to scheduling agent

### Scheduling Agent (`agents/scheduling_agent.py`)

- **A2A Receiver**: Handles incoming A2A messages
- **Calendar Integration**: Uses calendar MCP server
- **Time Calculation**: Calculates delivery times from ETA
- **Error Resilience**: Handles calendar server unavailability

### A2A Protocol (`agents/a2a_protocol.py`)

- **Message Structure**: Defines `A2AMessage` class
- **Validation**: Validates payload structure
- **Helpers**: `send_a2a_message()` and `receive_a2a_message()` functions

##  Testing

### Test MCP Server

```bash
# List tools
curl http://localhost:3333/mcp/tools

# Call menu tool
curl -X POST http://localhost:3333/mcp/call \
  -H "Content-Type: application/json" \
  -d '{"tool": "get_pizza_menu", "arguments": {}}'

# Place order
curl -X POST http://localhost:3333/mcp/call \
  -H "Content-Type: application/json" \
  -d '{"tool": "place_pizza_order", "arguments": {"pizza": "Margherita", "size": "large"}}'

# Track order
curl -X POST http://localhost:3333/mcp/call \
  -H "Content-Type: application/json" \
  -d '{"tool": "track_order", "arguments": {"order_id": "abc12345"}}'
```

### Test Agent Communication

See the example in the "Test A2A Communication" section above.

##  Evaluation Criteria Alignment

### # MCP Protocol Fidelity
- Proper tool definitions with complete schemas
- MCP-compliant endpoints (`/mcp/tools`, `/mcp/call`)
- Structured context objects for AI agents

### # A2A Correctness
- Structured message format with validation
- Explicit sender/receiver identification
- Timestamp tracking

### # Clean Agent Responsibilities
- **Ordering Agent**: User intent → Order placement
- **Scheduling Agent**: Order coordination → Delivery scheduling
- Clear separation of concerns

###  Documentation & Explainability
- Comprehensive README
- Code comments and docstrings
- Architecture diagrams (in `diagrams/`)

##  Regenerating Tools

When the OpenAPI spec changes:

```bash
python generate_server.py
```

This updates `mcp_server/tools/generated_tools.json` with new tool definitions. The MCP server automatically loads the updated schemas.

##  Development

### Adding New Tools

1. Add endpoint to `openai/pizza_openapi.yaml`
2. Run `python generate_server.py`
3. Implement tool handler in `mcp_server/tools/`
4. Add route in `mcp_server/server.py`

### Extending Agents

Agents can be extended to:
- Use LLMs for better NLU
- Add more sophisticated order validation
- Implement retry logic for MCP calls
- Add logging and monitoring

##  License

This project is part of an MCP challenge implementation.

##  Acknowledgments

Built to demonstrate:
- OpenAPI → MCP automation
- Agent-to-Agent communication
- MCP protocol compliance
- Clean architecture for AI agent systems

