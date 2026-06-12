# -*- coding: utf-8 -*-
from datetime import timedelta

from odoo import _, api, fields, models
from odoo.exceptions import UserError

BORROW_DURATION_DAYS = 7


class LibrarySlip(models.Model):
    _name = 'library.slip'
    _description = 'Borrowing Slip'
    _order = 'borrow_date desc'
    _rec_name = 'name'

    name = fields.Char(string='Reference', compute='_compute_name', store=True)
    book_id = fields.Many2one(
        comodel_name='library.book', string='Book', required=True,
        domain="[('state', 'in', ['available', 'returned'])]")
    student_id = fields.Many2one(
        comodel_name='library.student', string='Student', required=True)
    borrow_date = fields.Date(
        string='Borrowed Date', required=True, default=fields.Date.context_today)
    return_date = fields.Date(
        string='Return Date (due)', compute='_compute_return_date', store=True)
    state = fields.Selection(
        selection=[
            ('borrowed', 'Borrowed'),
            ('returned', 'Returned'),
            ('lost', 'Lost'),
        ],
        string='Status', default='borrowed', required=True)

    @api.depends('book_id', 'student_id')
    def _compute_name(self):
        for slip in self:
            book = slip.book_id.name or _('Book')
            student = slip.student_id.name or _('Student')
            slip.name = '%s - %s' % (book, student)

    @api.depends('borrow_date')
    def _compute_return_date(self):
        for slip in self:
            if slip.borrow_date:
                slip.return_date = slip.borrow_date + timedelta(days=BORROW_DURATION_DAYS)
            else:
                slip.return_date = False

    @api.model
    def create(self, vals):
        book = self.env['library.book'].browse(vals.get('book_id'))
        if book and book.state not in ('available', 'returned'):
            raise UserError(
                _('The book "%s" is not available for borrowing.') % book.name)
        slip = super().create(vals)
        slip.book_id.sudo().state = 'checked_out'
        return slip

    def action_return(self):
        """Librarian direct return — no review required."""
        for slip in self:
            if slip.state != 'borrowed':
                continue
            slip.sudo().book_id.state = 'returned'
            slip.sudo().state = 'returned'

    def action_return_wizard(self):
        """Student Return button — opens the review wizard."""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': _('Return Book & Leave a Review'),
            'res_model': 'library.return.review.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {'default_slip_id': self.id},
        }

    def action_report_lost(self):
        """Student Report as Lost button — opens the warning wizard."""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': _('Report Book as Lost'),
            'res_model': 'library.lost.warning.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {'default_slip_id': self.id},
        }

    @api.model
    def action_total_cost_summary(self):
        """Called from the Reports menu to print the PDF for the current student."""
        student = self.env['library.student'].sudo().search(
            [('user_id', '=', self.env.uid)], limit=1)
        if not student:
            raise UserError(_('Your account is not linked to a student profile.'))
        lost_slips = self.sudo().search(
            [('student_id', '=', student.id), ('state', '=', 'lost')])
        if not lost_slips:
            raise UserError(_('You have no lost books on record.'))
        return self.env.ref('library.action_report_total_cost').report_action(lost_slips)
