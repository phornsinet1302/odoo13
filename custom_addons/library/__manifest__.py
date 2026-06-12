# -*- coding: utf-8 -*-
{
    'name': 'Library',
    'version': '13.0.2.0.0',
    'summary': 'Manage students borrowing books from the library',
    'description': """
Library management
==================
Librarians manage books and students, and track borrowings (slips).
Students can browse books, check out, return, review, and report lost books.
""",
    'category': 'Services/Library',
    'author': 'Your Name',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/library_security.xml',
        'security/ir.model.access.csv',
        # Views (load before menus)
        'views/library_book_views.xml',
        'views/library_student_views.xml',
        'views/library_slip_views.xml',
        'views/library_review_views.xml',
        # Wizards
        'wizard/add_book_wizard_views.xml',
        'wizard/add_student_wizard_views.xml',
        'wizard/return_review_wizard_views.xml',
        'wizard/lost_warning_wizard_views.xml',
        # Report template first, then the actions that reference it
        'report/library_report_template.xml',
        'report/library_report_actions.xml',
        # Menus last (they reference all the actions above)
        'views/library_menus.xml',
    ],
    'application': True,
    'installable': True,
}
