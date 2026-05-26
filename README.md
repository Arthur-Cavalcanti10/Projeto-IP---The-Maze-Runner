# The Maze Runner (Pygame)

Jogo para dois jogadores implementado em Python usando `pygame`.

Como rodar:

1. Crie e ative um ambiente virtual (recomendado).
2. Instale dependências:

```bash
pip install -r requirements.txt
```

3. Execute o jogo:

```bash
python maze_runner.py
```

Controles:
- Pressione `Espaço` para lançar o dado no turno do jogador atual.
- `Esc` fecha o jogo.

Regras implementadas:
- Ordem dos jogadores definida por 2 dados no início (maior soma começa).
- Cada jogador começa com 10 pontos de vida (máx 10).
- Células com ações: branca, vermelha (-3 vida), verde (+1 vida), amarela (perde um turno), azul (joga de novo), preta (volta ao início).
- Jogadores podem compartilhar a mesma célula.

Criando um ambiente virtual (Windows)
----------------------------------

Recomendado usar um ambiente virtual Python para instalar dependências isoladamente.

1. Criar o ambiente (no diretório do projeto):

```powershell
python -m venv venv
```

2. Ativar no PowerShell (caso haja restrição de execução, permita temporariamente):

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned -Force
.\venv\Scripts\Activate.ps1
```

3. Ativar no CMD (alternativa):

```cmd
.\venv\Scripts\activate.bat
```

4. Atualizar pip e instalar dependências:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

5. Desativar o ambiente quando terminar:

```bash
deactivate
```

Dicas rápidas:
- No VS Code: abra a paleta (Ctrl+Shift+P) → "Python: Select Interpreter" → escolha o `venv` criado.
- Em WSL/Linux/macOS ative com `source venv/bin/activate`.
- Para salvar dependências instaladas: `pip freeze > requirements.txt`.

