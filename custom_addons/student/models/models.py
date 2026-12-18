# -*- coding: utf-8 -*-

# This file declares the database model for this module: what a "Student"
# record is and what information it stores. It contains no screen layout —
# that is defined separately in views/views.xml.

# Import from Odoo's framework:
#   models -> base class to inherit from when creating a new model
#   fields -> field types (Char, Integer, Many2one, ...) a model can have
from odoo import models, fields


# A model is a Python class based on models.Model. Each instance of this
# class will be one Student record (one row in the database table).
class Student(models.Model):
    # _name is the model's technical name ("table name" in the database).
    # Odoo turns "swe.student" into the table "swe_student".
    # Every other file refers to this model by this exact name, e.g.
    # <field name="model">swe.student</field> in views.xml.
    _name = "swe.student"

    # _description is the human-readable label shown in technical menus
    # (e.g. Settings > Technical). It is not shown in the normal form view.
    _description = "This is the student model."

    # --- Fields -------------------------------------------------------------
    # Each attribute below becomes a column on the swe_student table and,
    # once listed in a view, an input/displayed value on screen.
    #
    # fields.Char(...) creates a short text field (stored as varchar).
    # The text in quotes, e.g. "Name", is the field's label shown in views.
    # The attribute name on the left (name, name1, ...) is the field's
    # technical name used in code and XML views.
    #
    # "name" is also Odoo's conventional field for a record's main display
    # name, so it is used here as the student's primary name field.

    # Student's name.
    name = fields.Char("Name")

    # Additional placeholder text fields (rename/repurpose as needed).
    name1 = fields.Char("Name1")
    name2 = fields.Char("Name2")
    name3 = fields.Char("Name3")
    name4 = fields.Char("Name4")
