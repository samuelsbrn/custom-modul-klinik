from odoo import models, fields

class ProdukKlinik(models.Model):
    _inherit = 'product.template'

    is_obat = fields.Boolean(string='Merupakan Obat')
    is_jasa_medis = fields.Boolean(string='Merupakan Jasa/Tindakan')
    
    komposisi = fields.Char(string='Komposisi / Zat Aktif')
    dosis_anjuran = fields.Char(string='Dosis Anjuran')
    efek_samping = fields.Text(string='Perhatian / Efek Samping')
    
    durasi_tindakan = fields.Float(string='Estimasi Durasi (Menit)')