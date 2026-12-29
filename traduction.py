from deep_translator import MyMemoryTranslator
def Traducteur():
    try :
        texte = str(input('Entrez le texte à traduire \n')) #'Le document présente Python comme un langage de programmation puissant et accessible pour le traitement.'
        if not texte.strip() :
            print('Entrez un texte pour continuer')
            return ""
        print('Début de la traduction...', flush=True)
        traduit = MyMemoryTranslator(source='fr-FR', target='en-GB',).translate(texte)
        print('Traduction en Anglais \n',traduit)
    except Exception as e :
        print('Erreur :', e)
Traducteur()