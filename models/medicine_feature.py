from odoo import api, fields,models
from odoo.exceptions import UserError

class MedicineFeature(models.Model):
    _inherit="product.template"
    scientific_name=fields.Text(string="Scientific Name")
    description=fields.Text(string=" Description")
    seq_name=fields.Char(string="SKU",readonly=1)
    Manufacturer=fields.Many2one(comodel_name="res.partner",string="Manufacturer")
    classification=fields.Selection(
        [('is_medicine','Medicine'),
        ('not_medicine','Not Medicine')]
        ,default="is_medicine")
    
    @api.model
    def create(self, vals):
        if 'name' in vals:
            existing = self.search([('name', '=', vals['name'])], limit=1)
            if existing:
                # Warning مش Error
                raise UserError("Product name already exists, please check again.")
            
        if not vals.get('seq_name'):
            vals['seq_name'] = self.env['ir.sequence'].next_by_code('medicine_seq')
        return super().create(vals)