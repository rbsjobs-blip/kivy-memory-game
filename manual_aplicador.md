# Manual de Estrutura e Nomenclatura de Arquivos

Este manual detalha como estruturar os diretórios e nomear seus arquivos de imagem e áudio para que o Jogo da Memória funcione corretamente.

## Estrutura de Diretórios com Temas

Para suportar múltiplos temas, os arquivos de mídia agora são organizados dentro de uma pasta `themes`. Cada subpasta dentro de `themes` é considerada um tema separado.

A estrutura deve ser a seguinte:

```
/workspaces/codespaces-blank/
|
├── themes/
│   ├── daily_routine/
│   │   ├── images/
│   │   │   ├── card_back.png
│   │   │   ├── 0.png, 1.png, ...
│   │   └── audio/
│   │       ├── 0.wav, 1.wav, ...
│   │
│   └── animals/  (Exemplo de outro tema)
│       ├── images/
│       │   ├── card_back.png
│       │   ├── 0.png, 1.png, ...
│       └── audio/
│           ├── 0.wav, 1.wav, ...
|
├── main.py
└── ... (outros arquivos)
```

- **`themes/`**: A pasta principal para todos os temas.
- **`themes/[nome_do_tema]/`**: Cada tema tem sua própria pasta (ex: `daily_routine`).
- **`themes/[nome_do_tema]/images/`**: Contém todas as imagens para aquele tema específico.
- **`themes/[nome_do_tema]/audio/`**: Contém todos os sons para aquele tema específico.

---

## Regras para Nomear os Arquivos

O conceito principal permanece: cada **par** é unido por um número de ID. A imagem `0.png` sempre será o par do som `0.wav` **dentro do mesmo tema**.

### 1. Imagem do Verso da Carta

-   **Nome Obrigatório:** `card_back.png`
-   **Localização:** Dentro da pasta `images/` de **cada tema**.
-   **Função:** Imagem padrão para as cartas viradas para baixo. Cada tema pode ter seu próprio verso de carta.

### 2. Arquivos de Imagem (Frente da Carta)

-   **Localização:** `themes/[nome_do_tema]/images/`
-   **Formato do Nome:** `ID.png`
-   **Exemplos:** `themes/daily_routine/images/0.png`, `themes/animals/images/1.png`

### 3. Arquivos de Áudio

-   **Localização:** `themes/[nome_do_tema]/audio/`
-   **Formato do Nome:** `ID.wav` (ou `.mp3`, etc.)
-   **Exemplos:** `themes/daily_routine/audio/0.wav`, `themes/animals/audio/1.wav`

---

### Exemplo Prático (Tema "animals")

1.  **Par 0 (Gato):**
    -   Imagem: `themes/animals/images/0.png`
    -   Som: `themes/animals/audio/0.wav`

2.  **Par 1 (Cachorro):**
    -   Imagem: `themes/animals/images/1.png`
    -   Som: `themes/animals/audio/1.wav`

---

## Como Executar o Jogo (Windows CMD)

Siga estes passos no terminal `cmd.exe` do Windows para preparar o ambiente e rodar o jogo.

### Passo 1: Criar o Ambiente Virtual

```cmd
python -m venv venv
```

### Passo 2: Ativar o Ambiente Virtual

```cmd
.\venv\Scripts\activate
```

### Passo 3: Instalar as Dependências

```cmd
pip install kivy
```

### Passo 4: Executar o Jogo

Com o ambiente ativado e a Kivy instalada, você está pronto para jogar!

```cmd
python main.py
```
