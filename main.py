from email_reader import conectar_email, buscar_emails_nao_lidos

def classificar_email(remetente, assunto):
    """
    Classifica o e-mail como útil ou inútil baseado em regras.
    Retorna True se for inútil (lixo/marketing) ou False se for útil.
    """
    texto_para_analise = f"{remetente} {assunto}".lower()
    
    # REGRA 1: Prioridade Máxima. Se for do Classroom, é ÚTIL de imediato.
    if "classroom" in texto_para_analise:
        return False
        
    # REGRA 2: Filtro de Spam/Marketing. Se tiver essas palavras, é INÚTIL.
    termos_spam = ['no-reply', 'ofertas', 'marketing', 'newsletter', 'shein', 'mercadolivre', 'promocao', 'informativo', 'nao-responda', 'udemy']
    
    # Retorna True se achar algum termo de spam (logo, é lixo eletrônico)
    return any(termo in texto_para_analise for termo in termos_spam)

def executar_bot():
    print("Iniciando Radar de E-mails Importantes...\n")
    mail_conn = conectar_email()
    
    if not mail_conn:
        print("Falha na conexão.")
        return

    emails = buscar_emails_nao_lidos(mail_conn)
    print(f"Caixa de entrada conectada. {len(emails)} e-mails recentes encontrados.")
    print("Classificando mensagens...\n")

    uteis = []
    inuteis = []

    for email in emails:
        eh_inutil = classificar_email(email['remetente'], email['assunto'])
        
        if eh_inutil:
            inuteis.append(f"{email['remetente']} | Assunto: {email['assunto']}")
        else:
            # Se for útil, pegamos apenas os primeiros 500 caracteres do corpo
            # para não inundar o terminal com textos gigantes
            corpo_resumido = email['corpo'][:500]
            if len(email['corpo']) > 500:
                corpo_resumido += "\n... [Texto truncado] ..."
                
            uteis.append({
                "remetente": email['remetente'],
                "assunto": email['assunto'],
                "corpo": corpo_resumido
            })

    # --- EXIBIÇÃO DOS RESULTADOS ---
    
    print("=" * 60)
    print("📥 E-MAILS ÚTEIS / IMPORTANTES")
    print("=" * 60)
    if not uteis:
        print("Nenhum e-mail importante encontrado nesta verificação.\n")
    else:
        for u in uteis:
            print(f"🔍 DE: {u['remetente']}")
            print(f"📌 ASSUNTO: {u['assunto']}")
            print(f"📄 CONTEÚDO:\n{u['corpo']}\n")
            print("-" * 40 + "\n")

    print("=" * 60)
    print("🗑️ E-MAILS NÃO ÚTEIS (Marketing / Automáticos)")
    print("=" * 60)
    if not inuteis:
        print("Nenhum lixo eletrônico encontrado.")
    else:
        for i in inuteis:
            print(f"- {i}")

    mail_conn.logout()
    print("\nRadar finalizado!")

if __name__ == "__main__":
    executar_bot()