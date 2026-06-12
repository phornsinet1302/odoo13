# -*- coding: utf-8 -*-
from odoo import _, fields, models
from odoo.exceptions import UserError


class LostWarningWizard(models.TransientModel):
    """Warning popup before a student reports a book as lost."""
    _name = 'library.lost.warning.wizard'
    _description = 'Report Book as Lost'

    slip_id = fields.Many2one('library.slip', string='Slip', required=True)
    book_id = fields.Many2one(
        'library.book', string='Book', related='slip_id.book_id', readonly=True)
    price = fields.Float(
        string='Fine Amount', related='slip_id.book_id.price', readonly=True)

    def action_confirm_lost(self):
        self.ensure_one()
        slip = self.slip_id.sudo()
        if slip.state != 'borrowed':
            raise UserError(_('This book has already been returned or reported lost.'))
        slip.book_id.state = 'lost'
        slip.state = 'lost'
        # Refresh the Borrowed Books view.
        return self.env.ref('library.action_library_borrowed_books').read()[0]
