import imaplib
import email
import os
from email.header import decode_header
from dotenv import load_dotenv

load_dotenv()

EMAIL_ACCOUNT = os.getenv("EMAIL_ACCOUNT")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
IMAP_SERVER = "imap.gmail.com" 

def conectar_email():
    """Conecta ao servidor IMAP e retorna a instância."""
    try:
        mail = imaplib.IMAP4_SSL(IMAP_SERVER)
        mail.login(EMAIL_ACCOUNT, EMAIL_PASSWORD)
        return mail
    except Exception as e:
        print(f"Erro ao conectar: {e}")
        return None

def buscar_emails_nao_lidos(mail):
    """Busca e-mails não lidos na caixa de entrada e retorna seus conteúdos."""
    mail.select("inbox")
    status, mensagens = mail.search(None, "UNSEEN")
    
    if status != "OK":
        print("Nenhum e-mail novo encontrado.")
        return []

    lista_emails = mensagens[0].split()
    lista_emails = lista_emails[-5:]
    emails_processados = []

    for num in lista_emails:
        status, dados = mail.fetch(num, "(RFC822)")
        
        for resposta in dados:
            if isinstance(resposta, tuple):
                msg = email.message_from_bytes(resposta[1])
                assunto, encoding = decode_header(msg["Subject"])[0]
                
                if isinstance(assunto, bytes):
                    assunto = assunto.decode(encoding if encoding else "utf-8")
                
                remetente_bruto = msg.get("From")
                remetente_decodificado, encoding_remetente = decode_header(remetente_bruto)[0]
                if isinstance(remetente_decodificado, bytes):
                    remetente = remetente_decodificado.decode(encoding_remetente if encoding_remetente else "utf-8")
                else:
                    remetente = remetente_decodificado
                corpo = extrair_corpo_email(msg)
                
                emails_processados.append({
                    "id": num,
                    "remetente": remetente,
                    "assunto": assunto,
                    "corpo": corpo
                })
    
    return emails_processados

def extrair_corpo_email(msg):
    """Extrai o texto em texto plano do corpo do e-mail, lidando com diferentes codificações."""
    
    def decodificar_payload(part):
        payload_bytes = part.get_payload(decode=True)
        if not payload_bytes:
            return ""
        
        # Tenta descobrir o charset original do e-mail
        charset = part.get_content_charset()
        if charset is None:
            charset = "utf-8" # Assume utf-8 se não vier especificado
            
        try:
            # Tenta decodificar com o charset original
            return payload_bytes.decode(charset)
        except (LookupError, UnicodeDecodeError):
            # Se der erro (charset desconhecido ou caractere inválido), força a leitura 
            # substituindo o caractere problemático pelo símbolo '?' para não travar o bot
            return payload_bytes.decode("utf-8", errors="replace")

    if msg.is_multipart():
        for part in msg.walk():
            content_type = part.get_content_type()
            disposition = str(part.get("Content-Disposition"))
            
            if content_type == "text/plain" and "attachment" not in disposition:
                return decodificar_payload(part)
    else:
        return decodificar_payload(msg)
    
    return ""

if __name__ == "__main__":
    mail_conn = conectar_email()
    if mail_conn:
        print("Conectado com sucesso. Buscando e-mails não lidos...")
        novos_emails = buscar_emails_nao_lidos(mail_conn)
        for e in novos_emails:
            print(f"Assunto: {e['assunto']} | De: {e['remetente']}")
        mail_conn.logout()