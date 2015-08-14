__author__ = 'nnoel'

from openpyxl import load_workbook

FILENAME = '/Users/nnoel/Downloads/pampered-chef-tsv-08062015.xlsx'

COL_FILENAME = (0, 'fileName')
COL_LINE_NUMBER = (1, 'lineNumber')
COL_RULE = (2, 'rule')
COL_PRIORITY = (3, 'priority')
COL_STATE = (4, 'state')
COL_ELEMENT = (5, 'element')
COL_DESC = (6, 'description')

xls_filter = {
    COL_FILENAME[0]: ['tpccore-items.xml'],
    COL_PRIORITY[0]: ['H'],
    COL_STATE[0]: ['FAIL']
}


def row_passes_filter(row):
    passes = True
    for k, v in xls_filter.iteritems():
        passes &= row[k].value in v
        if not passes:
            return passes

    return passes


def extract_row_data(row):
    return {
        COL_FILENAME[1]: row[COL_FILENAME[0]].value,
        COL_LINE_NUMBER[1]: row[COL_LINE_NUMBER[0]].value,
        COL_RULE[1]: row[COL_RULE[0]].value,
        COL_PRIORITY[1]: row[COL_PRIORITY[0]].value,
        COL_STATE[1]: row[COL_STATE[0]].value,
        COL_ELEMENT[1]: row[COL_ELEMENT[0]].value,
        COL_DESC[1]: row[COL_DESC[0]].value,
    }


def fetch_issues():
    wb = load_workbook(FILENAME)
    sheet = wb.worksheets[0]

    results = list()

    for row in sheet.rows:
        if row_passes_filter(row):
            d = extract_row_data(row)
            results.append(d)

    return YReport(results)


class YReport:

    def __init__(self, rows):
        self.rows = rows
        self.types = set()
        for row in rows:
            self.types.add(row['element'])


if __name__ == '__main__':
    print len(fetch_issues().rows)

