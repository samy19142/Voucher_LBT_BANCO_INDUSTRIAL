from app import services , utils
import pandas as pd
from datetime import datetime
import time
if __name__ == "__main__":
    print("\nDebe crear la carpeta voucher_pdf y sus subcarpetas input y output en C:/ para colocar los archivos PDF y guardar los resultados respectivamente.\n\nColoque los archivos PDF en la carpeta C:/voucher_pdf/input y luego presione ENTER para iniciar el proceso de extracción de datos.\n\n")
    
    print("Creado por Samuel Saravia\n Whatsapp: +502 41384756 o 30464379 \n Email:sam.saravia2010@gmail.com")
    input("\nPresione ENTER para continuar...")
    
    start = time.perf_counter()
    path_directory = "C:/voucher_pdf/input"
    results = services.process_multiple_pdfs(path_directory)
    
    
    if results:
        
        dataframes = [pd.DataFrame([result]) for result in results]
        final_df = pd.concat(dataframes, ignore_index=True)
        
        time_execution = utils.stamp()
        export_path_excel = f"C:/voucher_pdf/output/extracted_data_{time_execution}.xlsx"
        export_path_csv = f"C:/voucher_pdf/output/extracted_data_{time_execution}.csv"
        
        final_df.to_excel(export_path_excel, index=False)
        final_df.to_csv(export_path_csv, index=False)
        end = time.perf_counter()
        print("Data extracted and saved to Excel en C:/voucher_pdf.\n\n")
        print("Total de registros procesados:", len(final_df))
        print(f"Tiempo de ejecución: {end - start:.2f} segundos")
        print("Ruta del archivo Excel:", export_path_excel)
        print("Ruta del archivo CSV:", export_path_csv)
        
    else:
        print("No data extracted from the document.")
            
    input("\nPresione ENTER para salir...")


 



