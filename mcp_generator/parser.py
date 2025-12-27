import yaml

def load_openapi(path):
    with open(path, "r") as f:
        return yaml.safe_load(f)

def extract_endpoints(spec):
    endpoints = []
    for path, methods in spec["paths"].items():
        for method, meta in methods.items():
            endpoints.append({
                "path": path,
                "method": method.upper(),
                "summary": meta.get("summary", ""),
                "parameters": meta.get("parameters", []),
                "requestBody": meta.get("requestBody")
            })
    return endpoints
