# Configuración Visual Studio Code

Para trabajar mejor con el proyecto en VS Code, copia este contenido en:
`.vscode/settings.json`

```json
{
    "python.defaultInterpreterPath": "${workspaceFolder}/backend",
    "python.linting.enabled": true,
    "python.linting.pylintEnabled": true,
    "[python]": {
        "editor.defaultFormatter": "ms-python.python",
        "editor.formatOnSave": true,
        "editor.rulers": [80, 120]
    },
    "[html]": {
        "editor.formatOnSave": true,
        "editor.defaultFormatter": "esbenp.prettier-vscode"
    },
    "[css]": {
        "editor.formatOnSave": true,
        "editor.defaultFormatter": "esbenp.prettier-vscode"
    },
    "files.exclude": {
        "**/__pycache__": true,
        "**/node_modules": true,
        "**/*.pyc": true,
        "**/.pytest_cache": true,
        "**/.venv": true
    },
    "editor.codeActionsOnSave": {
        "source.fixAll.pylint": true
    }
}
```

Y para `.vscode/launch.json`:

```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Flask",
            "type": "python",
            "request": "launch",
            "module": "flask",
            "env": {
                "FLASK_APP": "app.py",
                "FLASK_ENV": "development"
            },
            "args": ["run", "--host", "0.0.0.0"],
            "jinja": true,
            "cwd": "${workspaceFolder}/backend"
        }
    ]
}
```

Extensiones recomendadas:
- Python
- Pylance
- Flask
- Prettier
- SQLite
- Thunder Client (para probar API)
