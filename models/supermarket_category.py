# -*- coding: utf-8 -*-

from odoo import models, fields


class SupermarketCategory(models.Model):
    _name = 'supermarket.category'
    _description = 'Supermarket Category'
    _order = 'name'

    name = fields.Char(
        string='Category Name',
        required=True
    )

    active = fields.Boolean(
        string='Active',
        default=True
    )

    description = fields.Text(
        string='Description'
    )