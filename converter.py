import aspose.slides as slides
import os
import ctypes

# Fix for macOS libgdiplus detection
# We load the library globally so Aspose's internal CoreCLR can see it
try:
    # Try common Homebrew paths
    for path in ["/opt/homebrew/lib/libgdiplus.dylib", "/usr/local/lib/libgdiplus.dylib"]:
        if os.path.exists(path):
            ctypes.CDLL(path, mode=ctypes.RTLD_GLOBAL)
            break
except Exception:
    pass

def convert_pptx_to_pdf_mac(pptx_path, pdf_path):
    """
    Converts a PPTX file to PDF using Aspose.Slides for Python.
    No longer requires Microsoft PowerPoint to be installed.
    """
    pptx_path = os.path.abspath(pptx_path)
    pdf_path = os.path.abspath(pdf_path)
    
    try:
        # Load the presentation
        with slides.Presentation(pptx_path) as presentation:
            # Save the presentation to PDF format
            presentation.save(pdf_path, slides.export.SaveFormat.PDF)
        
        # Verify the file was actually created
        if os.path.exists(pdf_path):
            return True, "Success"
        else:
            return False, "Conversion finished but output file not found."
            
    except Exception as e:
        return False, f"Aspose Error: {str(e)}"

def get_output_path(pptx_path):
    """
    Generates the output path for the PDF based on the PPTX path.
    Convention: file_CONVERTED.pdf in the same directory.
    """
    abs_pptx = os.path.abspath(pptx_path)
    directory = os.path.dirname(abs_pptx)
    filename = os.path.basename(abs_pptx)
    name_without_ext = os.path.splitext(filename)[0]
    return os.path.join(directory, f"{name_without_ext}_CONVERTED.pdf")
