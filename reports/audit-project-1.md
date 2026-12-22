================================
ARCHITECTURE AUDIT REPORT
================================
Project: code-smells-project
Stack:   Python + Flask
Files:   4 analyzed | ~800 lines of code

## Summary
CRITICAL: 4 | HIGH: 5 | MEDIUM: 2 | LOW: 3

## Findings

### [CRITICAL] SQL Injection & Raw Queries
File: models.py:20-45
Description: Uso de concatenação de strings em queries SQL (`cursor.execute("SELECT * FROM produtos WHERE id = " + str(id))`).
Impact: Vulnerabilidade severa a SQL Injection.
Recommendation: Utilizar consultas parametrizadas com tuplas (`?`).

### [CRITICAL] Hardcoded Credentials
File: app.py:8
Description: `SECRET_KEY` hardcoded como `'minha-chave-super-secreta-123'`.
Impact: Exposição de segredos e chave de criptografia fraca no código fonte.
Recommendation: Carregar chaves de ambiente via `.env` ou módulo de configuração.

### [CRITICAL] God Class / God Method
File: models.py:1-350
Description: Arquivo único contém toda a persistência, lógica de negócio, regras de pedido, estoque e usuários.
Impact: Baixíssima coesão, alto acoplamento e impossibilidade de teste isolado.
Recommendation: Dividir em módulos separados por domínio (`models/produto.py`, `models/usuario.py`, `models/pedido.py`).

### [CRITICAL] RCE / Admin SQL Execution Risk
File: app.py:45-70
Description: Endpoint `/admin/query` executa comandos SQL recebidos diretamente do corpo da requisição JSON do cliente.
Impact: Acesso total irrestrito ao banco de dados, permitindo exclusão e vazamento de dados.
Recommendation: Remover endpoint de execução de query arbitrária em produção.

### [HIGH] Business Logic in Controllers / Routes
File: controllers.py:35-110
Description: Regras complexas de validação de estoque, cálculo de preço e manipulação de pedidos acopladas diretamente nos controladores de rotas.
Impact: Dificuldade de manutenção e reutilização de regras de negócio fora do contexto HTTP.
Recommendation: Extrair regras para uma camada de serviços dedicada (`services/`).

### [HIGH] Lack of Centralized Error Handling
File: controllers.py:10-15 (e múltiplos arquivos)
Description: Blocos `try/except` repetitivos retornando `jsonify({"erro": str(e)}), 500` em cada controller.
Impact: Duplicação de código e possível vazamento de detalhes de exceção interna para o cliente.
Recommendation: Implementar error handler global via `app.errorhandler()`.

### [MEDIUM] Falta de Paginação nas Listagens
File: controllers.py:5
Description: `listar_produtos` busca todos os registros da tabela sem paginação (`LIMIT`/`OFFSET`).
Impact: Gargalo de performance e alto consumo de memória com grande volume de dados.
Recommendation: Adicionar parâmetros de paginação `limit` e `offset`.

### [MEDIUM] Validação de Tipos Frágil
File: controllers.py:25
Description: Verificações manuais de chaves no dicionário sem validação de schema robusta (ex: Marshmallow ou Pydantic).
Impact: Dados corrompidos ou tipos inválidos passando para a camada de persistência.
Recommendation: Adicionar validação de payload baseada em schema.

### [LOW] Magic Numbers e Constantes Soltas
File: controllers.py:40
Description: Limites de tamanho de string (ex: `len(nome) < 2` ou `> 200`) hardcoded diretamente no código.
Impact: Dificuldade de alteração e falta de semântica clara.
Recommendation: Centralizar regras de validação em constantes descritivas.

### [LOW] Mensagens de Log Inconsistentes
File: controllers.py:8
Description: Uso de `print()` nativo para logar eventos em vez da biblioteca padrão `logging`.
Impact: Falta de níveis de log (INFO, ERROR, DEBUG) e timestamps estruturados.
Recommendation: Configurar a biblioteca `logging` do Python.

### [LOW] Falta de Type Hints
File: models.py:1-50
Description: Funções sem anotações de tipo nos parâmetros e retornos.
Impact: Menor legibilidade e ausência de checagem estática por IDEs.
Recommendation: Adicionar type hints em todas as funções.

================================
Total: 11 findings analyzed
================================
