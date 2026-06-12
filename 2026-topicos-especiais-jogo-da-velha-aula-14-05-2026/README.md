# Jogo da Velha — Instruções de execução

Pré-requisitos:
- Python 3.10+ instalado

Passos (PowerShell):

```powershell
cd "2026-topicos-especiais-jogo-da-velha-aula-14-05-2026\2026-topicos-especiais-jogo-da-velha-aula-14-05-2026"
python -m venv venv
.\venv\Scripts\Activate
pip install -r requirements.txt
# Executar versão console:
python index.py
# Ou executar versão GUI (requere pygame + áudio):
python gui.py
```

Se houver problema com áudio, comente as linhas `pygame.mixer.*` em `gui.py`.
