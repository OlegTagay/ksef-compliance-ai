import httpx
from pathlib import Path
from config.config import Settings


class KsefClient:
    def __init__(self):
        config = Settings()
        self.base_url = config.ksef_api
        self.token = config.ksef_token

        self.client = httpx.Client(
            base_url=self.base_url,
            headers={
                "KSeF-Token": self.token,
                "Accept": "application/json",
            },
            timeout=30
        )

    # -------------------------------
    # SYSTEM / HEALTH / TOKEN CHECK
    # -------------------------------
    def get_status(self):
        """
        Health-check для сервера (только проверка API)
        """
        response = self.client.get("/status/200")
        print(response)
        response.raise_for_status()
        return response.status_code

    def check_token(self):
        """
        POST /online/Token/Status — проверка валидности токена KSeF
        """
        response = self.client.post("/online/Token/Status", json={})
        print("RAW:", response.text)
        response.raise_for_status()
        return response.json()

    # -------------------------------
    # SEND INVOICE
    # -------------------------------
    def send_invoice(self, xml_path: str):
        """
        POST /online/Invoice/Send — отправка XML фактуры
        """
        xml_data = Path(xml_path).read_bytes()

        response = self.client.post(
            "/online/Invoice/Send",
            content=xml_data,
            headers={"Content-Type": "application/xml"}
        )
        print("RAW:", response.text)
        response.raise_for_status()
        return response.json()

    # -------------------------------
    # PROCESSING STATUS
    # -------------------------------
    def get_invoice_status(self, reference_number: str):
        """
        POST /online/Status — статус обработки документа
        """
        payload = {"referenceNumber": reference_number}

        response = self.client.post("/online/Status", json=payload)
        print("RAW:", response.text)
        response.raise_for_status()
        return response.json()

    # -------------------------------
    # DOWNLOAD INVOICE
    # -------------------------------
    def download_invoice(self, reference_number: str, out_path: str):
        """
        POST /online/Invoice/Download — получить XML фактуры
        """
        payload = {"referenceNumber": reference_number}

        response = self.client.post("/online/Invoice/Download", json=payload)
        print("RAW:", response.text)
        response.raise_for_status()

        # KSeF возвращает Base64 — проверяем
        data = response.json()

        if "invoice" in data:
            xml_base64 = data["invoice"]
            xml_bytes = httpx.Decoder.base64_decode(xml_base64)
            Path(out_path).write_bytes(xml_bytes)
            return out_path

        return data

    # -------------------------------
    # LIST / SEARCH INVOICES
    # -------------------------------
    def list_invoices(self, limit: int = 10):
        """
        POST /online/Inquiries/Invoice/List — поиск фактур
        """
        payload = {
            "pageSize": limit,
            "pageOffset": 0
        }

        response = self.client.post("/online/Inquiries/Invoice/List", json=payload)
        print("RAW:", response.text)
        response.raise_for_status()
        return response.json()