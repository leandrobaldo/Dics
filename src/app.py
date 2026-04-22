import streamlit as st
from services.blob_services import upload_blob
from services.credit_card_service import detect_credit_card_info

def configure_interface():
    st.title("Upload de arquivos DIO - Desafio 1 - Azure - Fake Docs")
    uploaded_file = st.file_uploader("Escolha um arquivo: ", type=["png", "jpg", "jpeg"])

    if uploaded_file is not None:
        fileName = uploaded_file.name

        # Enviar para o blob storage
        blob_url = upload_blob(uploaded_file, uploaded_file.name)


        if blob_url:
            st.write(f'Arquivo {fileName} enviado com sucesso para o Azure Blob Storage')

            # ✅ Fix 2: chamada real da função de detecção
            credit_card_info = detect_credit_card_info(blob_url)

            show_image_and_validation(blob_url, credit_card_info)
        else:
            st.write(f'Erro ao enviar o arquivo {fileName} para o Azure Blob Storage')


def show_image_and_validation(blob_url, credit_card_info):
    st.image(blob_url, caption="Imagem enviada", use_container_width=True)  # ✅ Fix 3: parâmetro atualizado
    st.write("Resultado de validação: ")

    if credit_card_info and credit_card_info.get("card_name"):  # ✅ Fix 4: uso de .get() para evitar KeyError
        st.markdown("<h1 style='color: green;'>Cartão Válido</h1>", unsafe_allow_html=True)
        st.write(f"Nome do Titular: {credit_card_info.get('card_name', 'N/A')}")
        st.write(f"Banco Emissor: {credit_card_info.get('bank_name', 'N/A')}")
        st.write(f"Data de Validade: {credit_card_info.get('expiry_date', 'N/A')}")  # ✅ Fix 5: typo "expery" → "expiry"
    else:
        st.markdown("<h1 style='color: red;'>Cartão Inválido</h1>", unsafe_allow_html=True)
        st.write("Este não é um cartão de crédito válido!")


if __name__ == "__main__":
    configure_interface()