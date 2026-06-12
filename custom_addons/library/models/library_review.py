# -*- coding: utf-8 -*-
from odoo import fields, models


class LibraryReview(models.Model):
    _name = 'library.review'
    _description = 'Book Review'
    _order = 'date desc'
    _rec_name = 'book_id'

    book_id = fields.Many2one('library.book', string='Book', required=True, ondelete='cascade')
    student_id = fields.Many2one('library.student', string='Student', required=True)
    slip_id = fields.Many2one('library.slip', string='Borrowing Slip')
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
    comment = fields.Text(string='Comment')
    date = fields.Date(string='Review Date', default=fields.Date.context_today)
