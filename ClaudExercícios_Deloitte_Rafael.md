# 🎯 Simulado Excel — Deloitte Audit Delivery Center
**Candidato:** Rafael Dutra | **Base:** `Simulado_Deloitte_Rafael.xlsx`

---

## 📂 Estrutura da Base de Dados

| Aba | Conteúdo |
|---|---|
| `Lançamentos` | 200 registros de lançamentos financeiros (com erros propositais!) |
| `Funcionários` | 30 funcionários com salários, cargos e filiais |
| `Suas_Respostas` | Área para você resolver as questões |
| `Gabarito_Parcial` | Dicas para quando travar |

---

## 🔥 Exercícios (do Básico ao Ninja)

### NÍVEL 1 — Aquecimento (SOMASE / CONT.SE)

**Exercício 1 — SOMASE**
> Na aba `Suas_Respostas`, célula B4, calcule o total de lançamentos da filial **Recife**.
> - Coluna de filial: `Lançamentos!C:C`
> - Coluna de valor: `Lançamentos!G:G`
> - Fórmula esperada: `=SOMASE(...)`

**Exercício 2 — CONT.SE**
> Quantos lançamentos estão com Status = **"Pendente"**?
> - Coluna de status: `Lançamentos!I:I`
> - Responda na célula B5

---

### NÍVEL 2 — Buscas (PROCV / PROCX)

**Exercício 3 — PROCV**
> Traga o salário do funcionário com ID **F003**.
> - Busque na aba `Funcionários`, coluna A (ID) → retorne coluna F (Salário)
> - Responda na célula B6

**Exercício 4 — PROCX com tratamento de erro**
> Use `PROCX` para buscar o Fornecedor do lançamento **"LC0099"**.
> Envolva com `SEERRO` para retornar "Não encontrado" se o ID não existir.
> - Responda na célula B7

---

### NÍVEL 3 — Limpeza de Dados (AUDITORIA REAL)

**Exercício 5 — Encontrar Valores Negativos**
> A base tem lançamentos com valores negativos (anomalias!). Use `CONT.SE` para contar quantos valores na coluna G são menores que zero.
> - Responda na célula B8

**Exercício 6 — SOMA ignorando células em branco/erro**
> Calcule o total geral da coluna Valor, **ignorando erros e células em branco**.
> - Dica: use `SOMASE` com critério `">"&0` ou `SEERRO` dentro de `SOMARPRODUTO`
> - Responda na célula B9

**Exercício 7 — Encontrar Duplicados**
> Na coluna Observacao, alguns lançamentos têm a flag "Duplicado". Use `CONT.SE` para contar quantos existem.
> - Responda na célula B10

---

### NÍVEL 4 — Análise Avançada

**Exercício 8 — Maior Lançamento**
> Qual o maior valor registrado na base de Lançamentos?
> - Use `MÁXIMO`
> - Responda na célula B11

**Exercício 9 — % de Aprovados**
> Qual o percentual de lançamentos com Status = "Aprovado" sobre o total?
> - Combine `CONT.SE` com `CONT.VALORES`
> - Formate como porcentagem
> - Responda na célula B12

**Exercício 10 — Funcionários Inativos**
> Quantos funcionários têm `Ativo = "Não"` na aba Funcionários?
> - Responda na célula B13

---

### NÍVEL NINJA 🥷 — ÍNDICE + CORRESP

**Exercício 11 — ÍNDICE + CORRESP**
> Traga o **Nome** do funcionário que tem o **maior salário** na empresa.
> - Sem PROCV! Use `ÍNDICE` + `CORRESP` + `MÁXIMO`
> - Fórmula modelo: `=ÍNDICE(Funcionários!B:B; CORRESP(MÁXIMO(Funcionários!F:F); Funcionários!F:F; 0))`
> - Responda na célula B14

**Exercício 12 — SOMASES (multi-critério)**
> Qual o total de lançamentos do **Departamento Financeiro** na **filial São Paulo** com **Status Aprovado**?
> - Use `SOMASES` com 3 critérios
> - Responda na célula B15

**Exercício 13 — Tabela Dinâmica (manual)**
> Crie uma nova aba chamada `Análise` e monte uma Tabela Dinâmica com:
> - Linhas: Filial
> - Valores: Soma de Valor e Contagem de lançamentos
> - Filtro: apenas Status = "Aprovado"

---

## 🧠 Gabarito Rápido (só abra se travar!)

| # | Resposta esperada |
|---|---|
| Ex.1 | `=SOMASE(Lançamentos!C:C,"Recife",Lançamentos!G:G)` |
| Ex.2 | `=CONT.SE(Lançamentos!I:I,"Pendente")` |
| Ex.3 | `=PROCV("F003",Funcionários!A:F,6,0)` |
| Ex.4 | `=SEERRO(PROCX("LC0099",Lançamentos!A:A,Lançamentos!F:F),"Não encontrado")` |
| Ex.5 | `=CONT.SE(Lançamentos!G:G,"<0")` |
| Ex.8 | `=MÁXIMO(Lançamentos!G:G)` |
| Ex.9 | `=CONT.SE(Lançamentos!I:I,"Aprovado")/CONT.VALORES(Lançamentos!I2:I201)` |
| Ex.11 | `=ÍNDICE(Funcionários!B:B;CORRESP(MÁXIMO(Funcionários!F:F);Funcionários!F:F;0))` |

---

## 📋 Avaliação do seu PDF (Cheat Sheet)

### ✅ Pontos fortes do seu PDF:
- Cobriu **PROCX, SOMASES, SEERRO, ÍNDICE+CORRESP** — exatamente o que a Deloitte cobra
- A seção de **atalhos de teclado** é ouro no teste presencial (velocidade conta)
- Mencionou **Formatação Condicional** e **Tabela Dinâmica** — dois favoritos de banca

### ⚠️ O que faltou no PDF (adicione antes da prova):
1. **SOMASES** (multi-critério) — a vaga menciona explicitamente "função condicional"
2. **CONT.SES** — mesma lógica do SOMASES
3. **Tratamento de dados sujos**: `ARRUMAR`, `TIRAR.ESPAÇOS`, `MAIÚSCULA/MINÚSCULA` — a vaga fala em "limpeza de base de dados"
4. **Referências absolutas com $** — citado na própria descrição da vaga ("fórmulas absolutas")
5. **CONT.VALORES vs CONT.NÚM** — diferença crítica quando tem células em branco
6. **Validação de dados** (Dados > Validação) — mencionado no próprio PDF mas sem exemplo

### 🎯 Veredicto: PDF está **7/10** para essa vaga específica. Com os 6 pontos acima, vai pra 10/10.
