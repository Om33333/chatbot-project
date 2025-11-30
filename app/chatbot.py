def simple_response(message: str) -> str:
    text = (message or '').strip().lower()
    if not text:
        return 'Je n\'ai rien reçu.'
    if any(w in text for w in ('bonjour','salut','hello')):
        return 'Bonjour ! Comment puis-je aider ?'
    if any(w in text for w in ('aide','help')):
        return 'Je peux répondre à des questions simples. Donnez-moi un exemple.'
    if 'merci' in text:
        return 'Avec plaisir !'
    return "Désolé, je n'ai pas compris — peux-tu reformuler ?"
