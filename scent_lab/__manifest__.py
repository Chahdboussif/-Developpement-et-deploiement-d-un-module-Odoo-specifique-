{
    'name': 'ScentLab',
    'version': '19.0.1.0.0',
    'summary': 'Parfums, séances de test et évaluations olfactives',
    'category': 'Productivity',
    'author': 'Équipe ScentLab - ENSA Khouribga',
    # 'product' = lien avec un module standard (exigé par le cahier des charges)
    'depends': ['base', 'product'],
    # L'ordre est important : sécurité, vues, rapport, menus, données
    'data': [
        'security/scent_security.xml',
        'security/ir.model.access.csv',
        'views/scent_perfume_views.xml',
        'views/scent_session_views.xml',
        'views/scent_evaluation_views.xml',
        'views/scent_perfume_product_views.xml',
        'report/scent_evaluation_report.xml',
        'views/scent_menu.xml',
        'data/scent_perfume_demo.xml',
        'data/scent_session_demo.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
