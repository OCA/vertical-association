# Copyright 2017 Tecnativa - David Vidal
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo import fields

from odoo.addons.contract.tests.test_contract import TestContractBase


class TestMembershipDelegateSetup(TestContractBase):
    _test_user_groups = None

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.partner2 = cls.env["res.partner"].create({"name": "Mrs. Odoo"})
        cls.product_1.product_tmpl_id.write(
            {
                "membership": True,
                "membership_date_from": fields.Date.from_string("2023-01-01"),
                "membership_date_to": fields.Date.from_string("2023-01-02"),
            }
        )
        cls.contract.delegated_member_id = cls.partner2

    def test_01_generate_and_delegate(self):
        """Invoices to a partner delegates membership to another one"""
        self.contract.recurring_create_invoice()
        # The contract and invoicing partner has no membership
        self.assertFalse(self.partner.member_line_ids)
        # It goes to the delegated partner
        self.assertTrue(self.partner2.member_line_ids)
