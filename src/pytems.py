import yitems
from yreport import YReport
from ygraph import YGraph
import config


if __name__ == '__main__':
    xml = open(config.ITEMS_XML_PATH).read()
    y_items = yitems.CreateFromDocument(xml)
    y_report = YReport(config.HYBRIS_REPORT_XLSX_FILE)
    y_graph = YGraph(y_items, y_report)
    y_graph.draw('new_items.png')






