# -*- coding: utf-8 -*-
from odoo import _, api, fields, models
from odoo.exceptions import UserError


class LibraryBook(models.Model):
    _name = 'library.book'
    _description = 'Library Book'
    _order = 'name'

    name = fields.Char(string='Title', required=True)
    author = fields.Char(string='Author')
    isbn = fields.Char(string='ISBN')
    price = fields.Float(string='Price (fine if lost)', digits=(10, 2))
    image = fields.Binary(string='Cover Image', attachment=True)

    # 4 states:
    # available  - on shelf, never been out or was re-stocked
    # checked_out - currently with a student
    # returned   - was borrowed and brought back (still loanable)
    # lost       - cannot be borrowed; student owes a fine
    state = fields.Selection(
        selection=[
            ('available', 'Available'),
            ('checked_out', 'Checked Out'),
            ('returned', 'Returned'),
            ('lost', 'Lost'),
        ],
        string='Status',
        default='available',
        required=True,
    )

    def action_checkout(self):
        """Called by the Student 'Check Out' button on the All Books kanban."""
        self.ensure_one()
        student = self.env['library.student'].sudo().search(
            [('user_id', '=', self.env.uid)], limit=1)
        if not student:
            raise UserError(
                _('Your account is not linked to a student profile. '
                  'Please ask the librarian to link your user account to a student.'))
        # Create the slip using sudo so the student's read-only access
        # on library.slip does not block the server-side operation.
        self.env['library.slip'].sudo().create({
            'book_id': self.id,
            'student_id': student.id,
        })
        # Refresh the All Books kanban after checkout.
        return self.env.ref('library.action_library_book_student').read()[0]

    def action_check_slip(self):
        """Open the active slip for this book in a read-only popup."""
        self.ensure_one()
        slip = self.env['library.slip'].sudo().search(
            [('book_id', '=', self.id), ('state', '=', 'borrowed')], limit=1)
        if not slip:
            raise UserError(_('No active borrowing slip found for "%s".') % self.name)
        return {
            'type': 'ir.actions.act_window',
            'name': _('Slip Details'),
            'res_model': 'library.slip',
            'res_id': slip.id,
            'view_mode': 'form',
            'target': 'new',
            'flags': {'mode': 'readonly'},
        }
