# Python Text to Speech (TTS)

Uma aplicação simples em **Python** que converte texto em áudio utilizando a biblioteca **gTTS (Google Text-to-Speech)**.

O script recebe um texto, gera um arquivo `.mp3` com a leitura e abre automaticamente o áudio no player padrão do sistema.

---

## 🚀 Funcionalidades

* Converter texto em fala
* Gerar arquivo de áudio `.mp3`
* Abrir automaticamente o áudio após a geração
* Suporte ao idioma português
* Código simples e fácil de modificar

---

## 📦 Tecnologias utilizadas

* Python 3
* gTTS (Google Text-to-Speech)

---

## 📂 Estrutura do projeto

```
text-to-speech-python
│
├── tts.py
├── README.md
└── requirements.txt
```

---

## ⚙️ Instalação

Clone o repositório:

```
git clone https://github.com/seu-usuario/text-to-speech-python.git
```

Entre na pasta do projeto:

```
cd text-to-speech-python
```

Instale as dependências:

```
pip install -r requirements.txt
```

---

## ▶️ Como executar

Execute o script:

```
python tts.py
```

O programa irá:

1. Converter o texto definido no script
2. Gerar o arquivo `fala.mp3`
3. Abrir automaticamente o áudio no player padrão

---

## 🧠 Exemplo de código

```python
from gtts import gTTS
import os

texto = "Olá, este é um exemplo de conversão de texto para fala usando Python."

tts = gTTS(text=texto, lang="pt")

arquivo = "fala.mp3"
tts.save(arquivo)

print("Áudio gerado com sucesso!")

os.startfile(arquivo)
```

---

## 📄 requirements.txt

```
gTTS
```

---

## 🌎 Idiomas suportados

O `gTTS` suporta diversos idiomas.
Exemplo para inglês:

```python
gTTS(text=texto, lang="en")
```

---

## 💡 Possíveis melhorias

* Receber texto via **linha de comando**
* Ler texto de **arquivo `.txt`**
* Interface gráfica simples
* Seleção de idioma
* Conversão de **PDF para áudio**

---

## 📜 Licença

Este projeto é livre para uso educacional e aprendizado.

---

## 👨‍💻 Autor

Projeto desenvolvido para estudo de **Python e automação**.
