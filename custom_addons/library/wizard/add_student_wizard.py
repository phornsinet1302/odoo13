# -*- coding: utf-8 -*-
from odoo import fields, models


class AddStudentWizard(models.TransientModel):
    _name = 'library.add.student.wizard'
    _description = 'Add New Student Wizard'

    name = fields.Char(string='Full Name', required=True)
    student_code = fields.Char(string='Student ID')
    email = fields.Char(string='Email')
    phone = fields.Char(string='Phone')
    image = fields.Binary(string='Photo', attachment=True)
    user_id = fields.Many2one('res.users', string='Related User')

    def action_create_student(self):
        self.ensure_one()
        self.env['library.student'].create({
            'name': self.name,
            'student_code': self.student_code,
            'email': self.email,
            'phone': self.phone,
            'image': self.image,
            'user_id': self.user_id.id,
        })
        # Refresh the All Students view automatically.
        return self.env.ref('library.action_library_student').read()[0]
