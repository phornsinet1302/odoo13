# -*- coding: utf-8 -*-
from odoo import fields, models


class LibraryStudent(models.Model):
    _name = 'library.student'
    _description = 'Library Student'
    _order = 'name'

    name = fields.Char(string='Full Name', required=True)
    student_code = fields.Char(string='Student ID')
    email = fields.Char(string='Email')
    phone = fields.Char(string='Phone')
    image = fields.Binary(string='Photo', attachment=True)
    # Link to an Odoo user so the student can log in and use the student menus.
    user_id = fields.Many2one('res.users', string='Related User', ondelete='set null')
