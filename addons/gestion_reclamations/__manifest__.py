{
    'name': 'Gestion des Réclamations',
    'version': '1.0',
    'category': 'Services',
    'summary': 'Module de gestion des réclamations internes',
    'description': """
        Module permettant de gérer les réclamations internes des employés
        - Création de réclamations
        - Suivi des statuts
        - Gestion des priorités
    """,
    'author': 'Ton Nom',
    'depends': ['base', 'hr'],
    'data': [
        'security/ir.model.access.csv',
        'views/reclamation_views.xml',
        'views/reclamation_menu.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}