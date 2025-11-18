# 📚 Raspador de Dicionário - Dicio.com.br

<div align="center">

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Status](https://img.shields.io/badge/status-active-success.svg)

**Script Python que extrai definições de palavras do Dicio.com.br e salva em CSV**

[Características](#-características) •
[Instalação](#-instalação) •
[Como Usar](#-como-usar) •
[Configuração](#️-configuração) •
[Exemplos](#-exemplos)

</div>

---

## 🎯 O que é?

Este projeto automatiza a extração de **definições de palavras em português** do site [Dicio.com.br](https://www.dicio.com.br/), gerando um arquivo CSV completo com milhares de palavras e seus significados.

### 🔄 Como Funciona?

```
┌─────────────────┐
│  1. Baixa lista │  ← ~260 mil palavras da USP
│   de palavras   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  2. Para cada   │  ← Acessa Dicio.com.br
│    palavra...   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  3. Extrai a    │  ← Faz web scraping
│   definição     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  4. Salva no    │  ← Arquivo DICIO.csv
│      CSV        │
└─────────────────┘
```

## ✨ Características

- ✅ **Robusto**: Tratamento de erros - não para se uma palavra falhar
- 📊 **Progresso Visual**: Acompanhe em tempo real quantas palavras foram processadas
- 📈 **Estatísticas**: Veja sucessos, erros e palavras não encontradas
- ⏱️ **Rate Limiting**: Delay automático entre requisições para não sobrecarregar o site
- 🎨 **Código Limpo**: Bem organizado e documentado
- 💻 **Portátil**: Funciona em Windows, Mac e Linux

## 📦 Instalação

### Pré-requisitos

- Python 3.7 ou superior
- pip (gerenciador de pacotes Python)

### Passo a Passo

1. **Clone ou baixe este repositório**
   ```bash
   git clone https://github.com/seu-usuario/raspador-dicio.git
   cd raspador-dicio
   ```

2. **Instale as dependências**
   ```bash
   pip install -r requirements.txt
   ```

   As dependências são:
   - `requests` - Para fazer requisições HTTP
   - `beautifulsoup4` - Para fazer parsing do HTML

## 🚀 Como Usar

### Uso Básico

```bash
python raspador.py
```

### ⚠️ IMPORTANTE: Configure antes de rodar!

Por padrão, o script processa **TODAS** as ~260 mil palavras, o que pode demorar **DIAS**!

**Para testar primeiro:**

1. Abra o arquivo `raspador.py`
2. Encontre a linha 19:
   ```python
   MAX_PALAVRAS = None
   ```
3. Mude para um número menor:
   ```python
   MAX_PALAVRAS = 100  # Processa apenas 100 palavras
   ```

## ⚙️ Configuração

No topo do arquivo `raspador.py`, você encontra estas configurações:

```python
# Nome do arquivo CSV de saída
ARQUIVO_CSV = 'DICIO.csv'

# Quantidade de palavras a processar
MAX_PALAVRAS = None  # None = todas (~260 mil) | 100 = apenas 100 palavras

# Delay entre requisições (em segundos)
DELAY_MIN = 0.5  # Mínimo de 0.5 segundos
DELAY_MAX = 1.5  # Máximo de 1.5 segundos
```

### 📝 Parâmetros Explicados

| Parâmetro | Descrição | Valores |
|-----------|-----------|---------|
| `ARQUIVO_CSV` | Nome do arquivo de saída | Qualquer nome terminando em `.csv` |
| `MAX_PALAVRAS` | Limite de palavras a processar | `None` (todas) ou número inteiro (ex: `100`) |
| `DELAY_MIN` | Tempo mínimo entre requisições | Em segundos (ex: `0.5`) |
| `DELAY_MAX` | Tempo máximo entre requisições | Em segundos (ex: `1.5`) |

## 📊 Exemplos

### Exemplo 1: Testar com 50 palavras

```python
MAX_PALAVRAS = 50
DELAY_MIN = 0.3
DELAY_MAX = 0.8
```

Tempo estimado: **~30 segundos**

### Exemplo 2: Processar 1000 palavras

```python
MAX_PALAVRAS = 1000
DELAY_MIN = 0.5
DELAY_MAX = 1.5
```

Tempo estimado: **~15-20 minutos**

### Exemplo 3: Processar TUDO (cuidado!)

```python
MAX_PALAVRAS = None
DELAY_MIN = 0.5
DELAY_MAX = 1.5
```

Tempo estimado: **~3-5 DIAS** ⚠️

## 📄 Formato do CSV

O arquivo gerado terá este formato:

```csv
Palavra,Definicao
a,"substantivo masculino Primeira letra do alfabeto..."
abacate,"substantivo masculino Fruto do abacateiro..."
abacaxi,"substantivo masculino Planta originária do Brasil..."
```

## 📺 Saída do Console

Durante a execução, você verá:

```
============================================================
RASPADOR DE DICIONÁRIO - DICIO.COM.BR
============================================================
Baixando lista de palavras...
✓ 261788 palavras carregadas
Processando apenas as primeiras 100 palavras

Arquivo 'DICIO.csv' criado

Iniciando raspagem de 100 palavras...
------------------------------------------------------------
[10/100] ✓ abacaxis                       | Sucessos: 8 | Erros: 2
[20/100] ✓ abadias                        | Sucessos: 16 | Erros: 4
[30/100] ✓ abafados                       | Sucessos: 21 | Erros: 9
...
------------------------------------------------------------

✓ CONCLUÍDO!
  Total processado: 100
  Definições encontradas: 70
  Não encontradas: 0
  Erros: 30

  Arquivo salvo: DICIO.csv
============================================================
```

### 📌 Símbolos de Status

- `✓` - Definição encontrada com sucesso
- `✗` - Erro ao buscar (geralmente 404 para palavras com acentos)
- `○` - Palavra não encontrada no dicionário

## 🛠️ Estrutura do Projeto

```
raspador-dicio/
│
├── raspador.py          # Script principal
├── requirements.txt     # Dependências Python
├── README.md           # Este arquivo
└── DICIO.csv           # Arquivo gerado (após executar)
```

## 🤔 Perguntas Frequentes

### Por que algumas palavras geram erro?

Palavras com acentos podem ter problemas de encoding na URL, gerando erros 404. Isso é normal e esperado.

### Posso interromper o script?

Sim! Pressione `Ctrl+C` no terminal. O progresso já salvo no CSV será mantido.

### Como continuar de onde parei?

O script sempre começa do zero. Para continuar, você precisaria modificar o código para pular as palavras já processadas.

### Quanto tempo demora?

- **100 palavras**: ~1 minuto
- **1.000 palavras**: ~15-20 minutos
- **10.000 palavras**: ~3-4 horas
- **260.000 palavras**: ~3-5 dias

## ⚖️ Considerações Legais

Este script é apenas para fins educacionais. Ao usar:

- ✅ Respeite os Termos de Serviço do Dicio.com.br
- ✅ Use delays apropriados para não sobrecarregar o servidor
- ✅ Não use os dados para fins comerciais sem permissão
- ✅ Dê crédito ao Dicio.com.br como fonte dos dados

## 🤝 Contribuindo

Sugestões e melhorias são bem-vindas! Sinta-se à vontade para:

1. Fork o projeto
2. Criar uma branch (`git checkout -b feature/melhoria`)
3. Commit suas mudanças (`git commit -am 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/melhoria`)
5. Criar um Pull Request

## 👨‍💻 Autor

**Ítalo S. Santos**

Desenvolvido com ❤️ para facilitar a criação de datasets de palavras em português.

Contribuições são bem-vindas!

---

<div align="center">

**⭐ Se este projeto foi útil, considere dar uma estrela!**

</div>
