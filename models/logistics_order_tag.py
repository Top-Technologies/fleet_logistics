from odoo import fields, models


class WbLogisticsOrderTag(models.Model):
    _name = 'wb.logistics.order.tag'
    _description = 'WB Fleet Logistics Order Tag'
    _order = 'name'

    name = fields.Char(string='Tag Name', required=True, index=True)
    active = fields.Boolean(default=True)

    _sql_constraints = [
        ('order_tag_name_unique', 'unique(name)', 'This logistics order tag already exists.'),
    ]
