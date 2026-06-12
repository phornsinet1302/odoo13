# -*- coding: utf-8 -*-
from odoo import _, fields, models
from odoo.exceptions import UserError


class ReturnReviewWizard(models.TransientModel):
    """Shown when a student returns a book. Collects an optional review."""
    _name = 'library.return.review.wizard'
    _description = 'Return Book & Leave a Review'

    slip_id = fields.Many2one('library.slip', string='Slip', required=True)
    book_id = fields.Many2one(
        'library.book', string='Book', related='slip_id.book_id', readonly=True)
    rating = fields.Selection(
        selection=[
            ('1', '★ Poor'),
            ('2', '★★ Fair'),
            ('3', '★★★ Good'),
            ('4', '★★★★ Very Good'),
            ('5', '★★★★★ Excellent'),
        ],
        string='Rating',
    )
    comment = fields.Text(string='Your Review (optional)')

    def action_confirm_return(self):
        self.ensure_one()
        slip = self.slip_id.sudo()
        if slip.state != 'borrowed':
            raise UserError(_('This book has already been returned or reported lost.'))

        # Create review if the student left one.
        if self.rating or self.comment:
            student = self.env['library.student'].sudo().search(
                [('user_id', '=', self.env.uid)], limit=1)
            self.env['library.review'].sudo().create({
                'book_id': slip.book_id.id,
                'student_id': student.id if student else slip.student_id.id,
                'slip_id': slip.id,
                'rating': self.rating,
                'comment': self.comment,
            })

        # Return the book and update states.
        slip.book_id.state = 'returned'
        slip.state = 'returned'

        # Refresh the Borrowed Books view.
        return self.env.ref('library.action_library_borrowed_books').read()[0]
