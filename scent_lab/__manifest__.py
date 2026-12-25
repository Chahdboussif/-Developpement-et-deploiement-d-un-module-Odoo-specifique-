{
    'name': 'ScentLab',
    'version': '1.0',
    'summary': 'Parfums, sessions de test et évaluations olfactives',
    'category': 'Productivity',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/scent_perfume_views.xml',
        'views/scent_evaluation_views.xml',
        'data/scent_perfume_demo.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
