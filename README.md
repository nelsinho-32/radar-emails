# 📧 Radar Automático de E-mails (Python)

Uma automação construída em Python para ler, triar e classificar e-mails de uma caixa de entrada (via protocolo IMAP). 

O objetivo do script é poupar tempo do usuário, separando automaticamente lixo eletrônico e e-mails de marketing das mensagens realmente importantes (como avisos de sistemas corporativos, plataformas de estudo ou contatos humanos).

## 🚀 Tecnologias Utilizadas
- **Python 3**
- `imaplib` e `email` (Bibliotecas nativas para conexão e extração de dados)
- `python-dotenv` (Gerenciamento seguro de variáveis de ambiente e credenciais)

## ⚙️ Funcionalidades
- Conexão segura ao servidor de e-mail sem expor senhas no código.
- Processamento e decodificação de cabeçalhos e corpos de e-mail (tratamento de UTF-8).
- Motor de regras customizáveis para filtragem de palavras-chave (Ex: priorização de mensagens contendo "classroom").
- Separação lógica entre processamento de dados e exibição no terminal.
