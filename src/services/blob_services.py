import os
import streamlit as st
from utils.Config import Config
from azure.storage.blob import BlobServiceClient


def upload_blob(file, file_name):
    try:
        # ✅ Fix 1: pontos trocados por underscores nas variáveis
        blob_service_client = BlobServiceClient.from_connection_string(Config.AZURE_STORAGE_CONNECTION_STRING)
        
        # ✅ Fix 2: get_blob_client precisa do container E do nome do arquivo
        blob_client = blob_service_client.get_blob_client(
            container=Config.CONTAINER_NAME,  # Fix 3: Config com C maiúsculo
            blob=file_name
        )
        
        # ✅ Fix 4: upload_blob é o método correto, sem pontos
        blob_client.upload_blob(file, overwrite=True)
        
        # ✅ Fix 5: a URL é montada assim, não blob.client_url
        return blob_client.url
    
    except Exception as ex:
        st.error(f'Erro ao enviar o arquivo para o Azure Blob Storage: {ex}')  # Fix 6: typo "errpr" → "error"
        return None