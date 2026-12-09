"""
Created on 2026-12-09

@author: wf
"""

import io
from datetime import date, datetime

import openpyxl

from spreadsheet.spreadsheet import ExcelDocument
from tests.basetest import BaseTest


class TestExcelFormat(BaseTest):
    """
    test number formats, column widths, wrap and text cells of an Excel document
    """

    def test_formats(self):
        doc = ExcelDocument(
            "formats",
            strings_to_numbers=False,
            date_format="dd.mm.yyyy",
            datetime_format="hh:mm",
        )
        lod = [
            {
                "id": "0000000042",
                "day": date(2099, 1, 5),
                "start": datetime(2099, 1, 5, 8, 15),
                "hours": 7.25,
                "text": "a long text " * 10,
            }
        ]
        doc.addTable("t", lod)
        doc.setColumnFormat("t", "hours", num_format="0.00", width=8)
        doc.setColumnFormat("t", "text", width=40, wrap=True)
        wb = openpyxl.load_workbook(io.BytesIO(doc.toBytesIO().getvalue()))
        ws = wb["t"]
        self.assertEqual("0000000042", ws["A2"].value)
        self.assertEqual("dd.mm.yyyy", ws["B2"].number_format)
        self.assertEqual("hh:mm", ws["C2"].number_format)
        self.assertEqual("0.00", ws["D2"].number_format)
        self.assertTrue(ws["E2"].alignment.wrap_text)
        self.assertAlmostEqual(40, ws.column_dimensions["E"].width, delta=1)
