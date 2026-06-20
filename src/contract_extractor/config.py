"""Domain configuration for Contract Keyword and Obligation Extractor."""

TITLE = 'Contract Keyword and Obligation Extractor'
PROBLEM = 'Reviewing long contracts for dates, amounts, and obligations is time-consuming.'
TARGET_CUSTOMERS = 'Consultants, procurement teams, property managers, and legal support staff.'
FIELDS = {'document': 'str', 'parties_found': 'float', 'dates_found': 'float', 'amounts_found': 'float', 'obligations_found': 'float', 'review_status': 'str'}
DERIVED_FIELDS = [{'name': 'items_found', 'op': 'sum_fields', 'fields': ['parties_found', 'dates_found', 'amounts_found', 'obligations_found']}]
KPI_DEFINITIONS = [{'label': 'Documents', 'op': 'count'}, {'label': 'Items extracted', 'op': 'sum', 'field': 'items_found'}, {'label': 'Obligations', 'op': 'sum', 'field': 'obligations_found'}]
ALERT_RULES = [{'field': 'dates_found', 'op': 'lt', 'value': 1, 'message': 'No dates found; manual review recommended'}]
SAMPLE_RECORDS = [{'document': 'supplier_agreement.txt', 'parties_found': 2, 'dates_found': 4, 'amounts_found': 3, 'obligations_found': 8, 'review_status': 'Pending'}, {'document': 'office_lease.txt', 'parties_found': 2, 'dates_found': 6, 'amounts_found': 5, 'obligations_found': 12, 'review_status': 'Reviewed'}]
