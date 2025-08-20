import os

# Define structure
structure = {
    "conf": {
        "config.yaml": "",
        "llm": {
            "mistral.yaml": ""
        },
        "tools": {
            "default.yaml": ""
        },
        "search_tool": {
            "duckduckgo.yaml": ""
        }
    },
    "tools": {
        "__init__.py": "",
        "duckduckgo.py": ""
    },
    "agent.py": "",
    "llm_setup.py": "",
    "memory.py": "",
    "prompt.py": "",
    "main.py": "",
    "requirements.txt": "",
    "README.md": "# Agentic AI Lab\n\nProject description here.\n",
    ".gitignore": "*.pyc\n__pycache__/\n.env\n"
}

BASE_DIR = "agentic-ai-lab"

def create_structure(base, struct):
    for name, content in struct.items():
        path = os.path.join(base, name)
        if isinstance(content, dict):
            os.makedirs(path, exist_ok=True)
            create_structure(path, content)
        else:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w") as f:
                f.write(content)

if __name__ == "__main__":
    create_structure(BASE_DIR, structure)
    print(f"✅ Project structure created in: {BASE_DIR}")
