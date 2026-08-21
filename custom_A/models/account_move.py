from odoo import models, fields


class AccountMoveClinic(models.Model):
    _inherit = 'account.move'

    is_split_bill = fields.Boolean(string='Is Split Bill', default=False)
    insurance_provider_id = fields.Many2one('res.partner', string='Insurance Provider')
    patient_covered_amount = fields.Monetary(string='Patient Covered Amount', currency_field='currency_id')
    insurance_covered_amount = fields.Monetary(string='Insurance Covered Amount', currency_field='currency_id')
