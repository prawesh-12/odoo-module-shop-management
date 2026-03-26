from odoo import models, fields

class Shop(models.Model):
    _name = 'shop.management'
    _description = 'Shop'

    name = fields.Char(string='Shop Name', required=True)
    phone_number = fields.Char(string='Phone Number')
    area = fields.Char(string='Area')
    address = fields.Text(string='Address')
    total_orders = fields.Integer(string='Total Orders')
