import os
import getpass
import pikepdf

def remove_pdf_passwords(
    pdf_folder: str, 
    password: str, 
    output_folder: str = None
):
    """
    Opens each PDF file in `pdf_folder` using `password`, and
    saves an unencrypted copy to `output_folder`.
    
    Parameters:
    -----------
    pdf_folder : str
        Path to the folder containing the PDF files.
        
    password : str
        Password used to open the protected PDFs.
        
    output_folder : str, optional
        Path to the folder where unencrypted files will be saved.
        If None, the unencrypted files will be saved in `pdf_folder`.
    """
    # If output folder not specified, save in the same directory
    if output_folder is None:
        output_folder = pdf_folder
    
    # Ensure output folder exists
    os.makedirs(output_folder, exist_ok=True)

    # Iterate over all files in pdf_folder
    for filename in os.listdir(pdf_folder):
        if filename.lower().endswith(".pdf"):
            pdf_path = os.path.join(pdf_folder, filename)
            
            # Construct output path: prefix "unencrypted_" or rename as needed
            output_filename = f"unencrypted_{filename}"
            output_path = os.path.join(output_folder, output_filename)
            
            try:
                # Attempt to open the PDF with the provided password
                with pikepdf.Pdf.open(pdf_path, password=password) as pdf:
                    # Save to a new file without a password
                    pdf.save(output_path)
                print(f"Successfully removed password from '{filename}' -> '{output_filename}'")
            
            except pikepdf._qpdf.PasswordError:
                print(f"Incorrect password or unable to open '{filename}'.")
            except Exception as e:
                print(f"Failed to process '{filename}': {e}")

# -------------------------
# Run the script:
# -------------------------
if __name__ == "__main__":
    pdf_folder_path = input("Enter folder containing password-protected PDFs: ").strip().strip('"')
    pdf_folder_path = os.path.abspath(pdf_folder_path)

    if not os.path.isdir(pdf_folder_path):
        print(f"Folder does not exist: {pdf_folder_path}")
        raise SystemExit(1)

    password_for_all = getpass.getpass("Enter PDF password: ")

    parent_folder = os.path.dirname(pdf_folder_path)
    output_folder_path = os.path.join(parent_folder, "unencrypted")

    remove_pdf_passwords(pdf_folder_path, password_for_all, output_folder_path)