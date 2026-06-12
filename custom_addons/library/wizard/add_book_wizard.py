# -*- coding: utf-8 -*-
from odoo import fields, models


class AddBookWizard(models.TransientModel):
    _name = 'library.add.book.wizard'
    _description = 'Add New Book Wizard'

    name = fields.Char(string='Title', required=True)
    author = fields.Char(string='Author')
    isbn = fields.Char(string='ISBN')
    price = fields.Float(string='Price (fine if lost)', digits=(10, 2))
    image = fields.Binary(string='Cover Image', attachment=True)

    def action_create_book(self):
        self.ensure_one()
        self.env['library.book'].create({
            'name': self.name,
            'author': self.author,
            'isbn': self.isbn,
            'price': self.price,
            'image': self.image,
        })
        # Return the All Books action so the view refreshes automatically.
        return self.env.ref('library.action_library_book').read()[0]
