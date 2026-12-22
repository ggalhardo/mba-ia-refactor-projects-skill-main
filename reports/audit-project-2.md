================================
ARCHITECTURE AUDIT REPORT
================================
Project: ecommerce-api-legacy
Stack:   Node.js + Express + SQLite
Files:   3 analyzed | ~300 lines of code

## Summary
CRITICAL: 3 | HIGH: 4 | MEDIUM: 2 | LOW: 2

## Findings

### [CRITICAL] God Class / God Manager
File: src/AppManager.js:1-200
Description: Classe monolítica gerencia banco em memória, rotas de checkout, relatórios financeiros complexos e remoção de usuários em um único arquivo.
Impact: Violação extrema de Single Responsibility Principle (SRP).
Recommendation: Separar em `models/`, `controllers/` e `routes/`.

### [CRITICAL] Synchronous/Nested Callback Hell (N+1 Query)
File: src/AppManager.js:120-190
Description: Rota `/api/admin/financial-report` executa loops encadeados assíncronos (`courses.forEach` dentro de `db.all`, consultando pagamentos e usuários por item).
Impact: Alto risco de vazamento de conexões, lentidão severa e N+1 queries.
Recommendation: Substituir por queries JOIN otimizadas em SQL.

### [CRITICAL] Weak Hashing / Hardcoded Crypto
File: src/utils.js (badCrypto function)
Description: Uso de função de hash fraca/customizada ou senha padrão hardcoded (`123456`) no cadastro automático de usuário.
Impact: Falha grave de segurança no armazenamento de senhas de usuários.
Recommendation: Utilizar `bcrypt` ou `argon2` para hashing seguro de senhas.

### [HIGH] Business Logic and Database Operations in Route Handlers
File: src/AppManager.js:25-115
Description: A rota `/api/checkout` valida dados, consulta estoque/cursos, processa pagamento simulado, grava matrículas e logs tudo no callback da rota.
Impact: Impossibilidade de testar a lógica de checkout de forma isolada sem disparar o servidor HTTP.
Recommendation: Extrair lógica de checkout para um service/controller dedicado.

### [HIGH] Falta de Tratamento de Erros Adequado
File: src/AppManager.js:50-80
Description: Retornos de erro HTTP 500 genéricos sem log detalhado do erro real ou rastreabilidade.
Impact: Difícil diagnóstico de falhas em produção.
Recommendation: Adicionar middleware centralizado de tratamento de erros do Express.

### [HIGH] Banco de Dados em Memória Volátil
File: src/AppManager.js:5
Description: Uso de banco SQLite em memória (`:memory:`) sem persistência em disco.
Impact: Perda de dados a cada reinicialização da aplicação.
Recommendation: Configurar banco SQLite baseado em arquivo ou PostgreSQL.

### [HIGH] Hardcoded Configs e Chaves
File: src/utils.js
Description: Chaves de API de pagamento (`paymentGatewayKey`) e porta expostas diretamente em arquivo utilitário.
Impact: Falha de segurança e configuração engessada.
Recommendation: Utilizar variáveis de ambiente (`process.env`).

### [MEDIUM] Ausência de Validação de Input Robustas
File: src/AppManager.js:25
Description: Apenas verificação superficial de nulidade (`if (!u || !e || !cid || !cc)`) sem validação de formato de e-mail ou número de cartão.
Impact: Inserção de dados inválidos ou malformados no sistema.
Recommendation: Utilizar biblioteca de validação como Joi ou Zod.

### [MEDIUM] Resposta de Deleção Incompleta
File: src/AppManager.js:195
Description: Rota `DELETE /api/users/:id` remove o usuário mas deixa registros órfãos nas tabelas de matrículas e pagamentos.
Impact: Integridade referencial comprometida no banco de dados.
Recommendation: Adicionar chaves estrangeiras com `ON DELETE CASCADE` ou transação de limpeza.

### [LOW] Magic Strings em Status de Pagamento
File: src/AppManager.js:65
Description: Uso de strings mágicas `'PAID'` e `'DENIED'` espalhadas pelo código.
Impact: Risco de erros de digitação.
Recommendation: Utilizar constantes ou Enum.

### [LOW] Falta de Documentação de API
File: src/api.http
Description: Arquivo de requisições HTTP presente mas sem documentação descritiva atualizada.
Impact: Dificuldade de onboarding de novos desenvolvedores.
Recommendation: Documentar endpoints com Swagger/OpenAPI.

================================
Total: 11 findings analyzed
================================
