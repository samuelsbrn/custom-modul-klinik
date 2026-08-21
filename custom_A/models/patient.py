from odoo import models, fields

class ClinicPatient(models.Model):
    _inherit = 'res.partner'

    # Field ini yang dibaca oleh aplikasi POS Anda untuk filter pasien
    is_clinic_patient = fields.Boolean(string='Adalah Pasien Klinik', default=False)
    
    # Field tambahan sesuai rencana awal
    nik_ktp = fields.Char(string='NIK / KTP')
    blood_type = fields.Selection([
        ('A', 'A'),
        ('B', 'B'),
        ('AB', 'AB'),
        ('O', 'O')
    ], string='Golongan Darah')
    tinggi_badan = fields.Float(string='Tinggi Badan (cm)')
    berat_badan = fields.Float(string='Berat Badan (kg)')
    riwayat_penyakit = fields.Text(string='Riwayat Penyakit')
    allergy_history = fields.Text(string='Riwayat Alergi')
    emergency_contact_name = fields.Char(string='Nama Kontak Darurat')
    emergency_contact_phone = fields.Char(string='Telepon Kontak Darurat')