from bs4 import BeautifulSoup

# Charger le fichier HTML (remplacez 'page.html' par le nom de votre fichier)
with open('page.html', 'r', encoding='utf-8') as f:
    html_content = f.read()

soup = BeautifulSoup(html_content, 'html.parser')

# Trouver tous les éléments de liste qui contiennent des commentaires
comments = soup.find_all('li', class_='ItemComment')

for i, comment in enumerate(comments, 1):
    # Extraction de l'auteur
    author_tag = comment.find('a', class_='Username')
    author = author_tag.get_text(strip=True) if author_tag else "Inconnu"

    # Extraction de la date
    date_tag = comment.find('time')
    date = date_tag.get('title') if date_tag else "Date inconnue"

    # Extraction du message
    # On cible la div "Message userContent"
    message_div = comment.find('div', class_='Message userContent')
    
    if message_div:
        # Nettoyage spécifique pour MathJax : on enlève les versions masquées 
        # pour ne garder que le texte lisible ou les scripts de mathématiques
        for mathjax_preview in message_div.find_all(class_='MathJax_Preview'):
            mathjax_preview.decompose()
        for mathjax_assist in message_div.find_all(class_='MJX_Assistive_MathML'):
            mathjax_assist.decompose()
            
        message_text = message_div.get_text(separator=' ', strip=True)
    else:
        message_text = "Message vide"

    print(f"--- Message #{i} ---")
    print(f"Auteur : {author}")
    print(f"Date   : {date}")
    print(f"Contenu: {message_text}")
    print("\n" + "="*50 + "\n")