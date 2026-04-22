from azure.core.credentials import AzureKeyCredential
from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.ai.documentintelligence.models import AnalyzeDocumentRequest
from utils.Config import Config


def detect_credit_card_info(card_url):  # ✅ Fix 1: nome correto da função
    try:
        credential = AzureKeyCredential(Config.KEY)

        document_client = DocumentIntelligenceClient(Config.ENDPOINT, credential)

        # ✅ Fix 2: pontos trocados por underscores
        poller = document_client.begin_analyze_document(
            "prebuilt-creditCard",
            AnalyzeDocumentRequest(url_source=card_url)
        )

        # ✅ Fix 3: .result() é um método, não uma chamada direta
        result = poller.result()

        # ✅ Fix 4: extrair os campos do resultado corretamente
        document = result.documents[0] if result.documents else None
        if not document:
            return None

        fields = document.fields
        return {
            "card_name": fields.get("CardHolderName", {}).get("content"),
            "bank_name": fields.get("IssuingBank", {}).get("content"),
            "expiry_date": fields.get("ExpirationDate", {}).get("content")
        }

    except Exception as ex:
        return None