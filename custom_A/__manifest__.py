{
    'name': 'POS Klinik Integrasi',
    'version': '1.0',
    'summary': 'Modul backend ERP untuk integrasi data Pasien dan Obat ke aplikasi POS.',
    'description': """
        Modul ini mengelola tabel pos.patient untuk data pasien klinik 
        dan memperluas product.template untuk manajemen obat/jasa medis.
    """,
    'category': 'Healthcare',
    'author': 'Developer',
    'depends': ['base', 'contacts', 'product', 'account', 'stock'],
    'data': [
        'views/product_views.xml',
        'views/views.xml',
        'views/account_move_view.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}