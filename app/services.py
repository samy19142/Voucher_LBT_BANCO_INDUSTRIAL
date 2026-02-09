import pathlib
from app.parsing import extract_text_from_pdf,cut_start_to_end,cut_between,remove_newlines,extract_regex
from app.utils import save_to_txt,get_name_file

def process_pdf(filePath):
    
    pdf_text_raw = extract_text_from_pdf(filePath)
    pdf_text_one_voucher = cut_start_to_end(pdf_text_raw, "Voucher")

    name_voucher = get_name_file(filePath)
    llave_transaccion = remove_newlines(cut_between(pdf_text_one_voucher, "Llave de la Transacción:", "Estado de la Transacción:", include_markers=False, case_sensitive=False, first_only=True))
    estado_transaccion = remove_newlines(cut_between(pdf_text_one_voucher, "Estado de la Transacción:", "Fecha:", include_markers=False, case_sensitive=False, first_only=True))
    fecha_transaccion = remove_newlines(cut_between(pdf_text_one_voucher,"Fecha:","Procesado:", include_markers=False, case_sensitive=False, first_only=True))
    procesado_transaccion = extract_regex(pdf_text_one_voucher, r"Procesado:\s*(\d{2}/\d{2}/\d{4}\s-\s*\d{2}:\d{2}:\d{2})", first_only=True)

    cliente_ordenante_transaction = cut_between(pdf_text_one_voucher, "Cliente Ordenante:", "Institución Ordenante:", include_markers=False, case_sensitive=False, first_only=True)

    cliente_ordenante_transaction = cliente_ordenante_transaction.replace("\n", "|").strip() if cliente_ordenante_transaction else None

    institucion_ordenante_transaction = remove_newlines(cut_between(pdf_text_one_voucher, "Institución Ordenante:", "Cliente Beneficiario:", include_markers=False, case_sensitive=False, first_only=True))

    cliente_beneficiario_transaction = cut_between(pdf_text_one_voucher, "Cliente Beneficiario:", "Concepto:", include_markers=False, case_sensitive=False, first_only=True)

    cliente_beneficiario_transaction = cliente_beneficiario_transaction.replace("\n", "|").strip() if cliente_beneficiario_transaction else None

    deudor_case_1 = remove_newlines(cut_between(pdf_text_one_voucher, "Deudor / Cuenta del Deudor:", "Agente Deudor / Cuenta del Agente Deudor:", include_markers=False, case_sensitive=False, first_only=True))
    deudor_case_2 = remove_newlines(cut_between(pdf_text_one_voucher, "Deudor / Cuenta del Deudor:", "Acreedor / Cuenta del Acreedor:", include_markers=False, case_sensitive=False, first_only=True))
    deudor_transaction = deudor_case_1 if deudor_case_1 else deudor_case_2

    agente_deudor_transaction = remove_newlines(cut_between(pdf_text_one_voucher, "Agente Deudor / Cuenta del Agente Deudor:","Acreedor / Cuenta del Acreedor:", include_markers=False, case_sensitive=False, first_only=True))

    acreedor_case_1 = remove_newlines(cut_between(pdf_text_one_voucher, "Acreedor / Cuenta del Acreedor:", "Agente Acreedor / Cuenta Agente Acreedor:", include_markers=False, case_sensitive=False, first_only=True))
    acreedor_case_2 = remove_newlines(cut_between(pdf_text_one_voucher, "Acreedor / Cuenta del Acreedor:", "Concepto:", include_markers=False, case_sensitive=False, first_only=True))
    acreedor_transaction = acreedor_case_1 if acreedor_case_1 else acreedor_case_2

    agente_acreedor_transaction = remove_newlines(cut_between(pdf_text_one_voucher, "Agente Acreedor / Cuenta Agente Acreedor:", "Concepto:", include_markers=False, case_sensitive=False, first_only=True))

    concepto_transaction = remove_newlines(cut_between(pdf_text_one_voucher, "Concepto:", "Valor (", include_markers=False, case_sensitive=False, first_only=True))

    valor_case_1 = extract_regex(cut_between(pdf_text_one_voucher, "Valor (", "BANCO", include_markers=False, case_sensitive=False, first_only=True),"\d[\d.,]*", first_only=True)
    valor_case_2 = extract_regex(pdf_text_one_voucher, r"Valor\s*\([a-zA-Z]{3}\)\n*:\s*([\d,]+(?:\.\d+)?)", first_only=True)
    valor_transaction = valor_case_1 if valor_case_1 else valor_case_2

    moneda_transaction = extract_regex(pdf_text_one_voucher, r"Valor\s*\(([a-zA-Z]{3})\)", first_only=True)

    data = {
        "Nombre Voucher": name_voucher,
        "Llave de la Transacción": llave_transaccion,
        "Estado de la Transacción": estado_transaccion,
        "Fecha": fecha_transaccion,
        "Procesado": procesado_transaccion,
        "Cliente Ordenante": cliente_ordenante_transaction,
        "Institución Ordenante": institucion_ordenante_transaction,
        "Cliente Beneficiario": cliente_beneficiario_transaction,
        "Deudor / Cuenta del Deudor": deudor_transaction,
        "Agente Deudor / Cuenta del Agente Deudor": agente_deudor_transaction,
        "Acreedor / Cuenta del Acreedor": acreedor_transaction,
        "Agente Acreedor / Cuenta Agente Acreedor": agente_acreedor_transaction,
        "Concepto": concepto_transaction,
        "Valor": valor_transaction,
        "Moneda": moneda_transaction
    }
    
    if data:
        return data
    else:
        return None

def process_multiple_pdfs(file_paths):
    results = []
    files = list(pathlib.Path(file_paths).glob("*.pdf"))
    if not files:
        print(f"No se encontraron archivos PDF en el directorio: {file_paths}")
        return results
    for file in pathlib.Path(file_paths).glob("*.pdf"):
        result = process_pdf(file)
        if result:
            results.append(result)
    return results