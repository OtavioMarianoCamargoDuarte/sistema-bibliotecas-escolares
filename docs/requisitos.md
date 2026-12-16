# Requisitos do Sistema

## 1. Perfis de acesso

O sistema possuirá três perfis principais de usuários:

### 1.1 Profissional da Biblioteca

- Cadastrar, consultar, editar e inativar livros.
- Gerenciar exemplares físicos.
- Cadastrar e gerenciar leitores.
- Registrar empréstimos e devoluções.
- Consultar atrasos e histórico de movimentações.
- Gerar relatórios da biblioteca.

### 1.2 Gestão Escolar

- Consultar o acervo.
- Consultar informações sobre empréstimos e devoluções.
- Visualizar indicadores e relatórios administrativos.
- Acompanhar a situação geral da biblioteca.

### 1.3 Desenvolvedor

- Gerenciar configurações técnicas.
- Gerenciar contas e permissões de acesso.
- Realizar manutenção e atualizações.
- Consultar registros técnicos e de auditoria, respeitando as autorizações de acesso aos dados pessoais.

## 2. Requisitos funcionais

### RF01 — Autenticação

O sistema deverá permitir acesso por meio de usuário e senha individuais.

### RF02 — Controle de permissões

O sistema deverá restringir funcionalidades conforme o perfil do usuário.

### RF03 — Cadastro de livros

O sistema deverá permitir cadastrar, consultar, editar e inativar títulos do acervo.

### RF04 — Controle de exemplares

O sistema deverá controlar individualmente cada exemplar físico de um título.

### RF05 — Cadastro de leitores

O sistema deverá permitir cadastrar, consultar, editar e inativar leitores.

### RF06 — Empréstimos

O sistema deverá registrar empréstimos vinculados a leitores e exemplares físicos.

### RF07 — Devoluções

O sistema deverá registrar devoluções e atualizar a disponibilidade dos exemplares.

### RF08 — Controle de atrasos

O sistema deverá identificar empréstimos com prazo de devolução vencido.

### RF09 — Renovação

O sistema deverá permitir renovar empréstimos conforme as regras configuradas.

### RF10 — Histórico

O sistema deverá manter o histórico das movimentações realizadas.

### RF11 — Relatórios

O sistema deverá disponibilizar relatórios administrativos e operacionais.

### RF12 — Auditoria

O sistema deverá registrar operações relevantes e identificar o usuário responsável.

## 3. Requisitos não funcionais

### RNF01 — Segurança

O sistema deverá proteger o acesso às informações por meio de autenticação e controle de permissões.

### RNF02 — Proteção de dados

O sistema deverá respeitar os princípios da Lei Geral de Proteção de Dados (LGPD), coletando somente informações necessárias.

### RNF03 — Usabilidade

A interface deverá ser simples, intuitiva e adequada à rotina dos profissionais da biblioteca.

### RNF04 — Manutenção

O código deverá ser organizado em módulos, facilitando correções e futuras melhorias.

### RNF05 — Expansibilidade

A arquitetura deverá permitir uma futura expansão para outras unidades escolares.

### RNF06 — Rastreabilidade

As operações relevantes deverão possuir registros de data, horário e usuário responsável.

## 4. Observações

Os requisitos deste documento representam uma proposta inicial. As funcionalidades, permissões e regras de negócio deverão ser validadas com os profissionais envolvidos antes da implementação definitiva.
