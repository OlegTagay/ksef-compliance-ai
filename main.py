from config.config import Settings
from ksef.client import KsefClient

if __name__ == "__main__":
    app = KsefClient()
    app.send_invoice("invoices/invoice_010101.xml")