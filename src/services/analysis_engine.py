import fitz
from PIL import Image
import numpy as np
from decimal import Decimal, getcontext
from typing import List, Dict
import io

# Set decimal precision for RNF1
getcontext().prec = 28

class AnalysisEngine:
    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path
        self.doc = fitz.open(pdf_path)

    def analyze(self) -> List[Dict]:
        results = []
        for page_num in range(len(self.doc)):
            page = self.doc.load_page(page_num)
            
            # 1. Extracción de páginas con PyMuPDF (as RGB for Pillow conversion)
            pix = page.get_pixmap(colorspace=fitz.csRGB)
            img_data = pix.tobytes("ppm")
            
            # 2. Conversión a espacio de color CMYK con Pillow
            img = Image.open(io.BytesIO(img_data)).convert("CMYK")
            
            # 3. Cálculo de cobertura por canal utilizando NumPy
            img_array = np.array(img)
            
            c_channel = img_array[:, :, 0]
            m_channel = img_array[:, :, 1]
            y_channel = img_array[:, :, 2]
            k_channel = img_array[:, :, 3]
            
            # 3.1 RF2.4: Omisión de blancos
            if np.sum(img_array) == 0:
                continue
                
            total_pixels = img_array.shape[0] * img_array.shape[1]
            possible_sum_per_channel = total_pixels * 255
            
            c_coverage = Decimal(int(np.sum(c_channel))) / Decimal(possible_sum_per_channel)
            m_coverage = Decimal(int(np.sum(m_channel))) / Decimal(possible_sum_per_channel)
            y_coverage = Decimal(int(np.sum(y_channel))) / Decimal(possible_sum_per_channel)
            k_coverage = Decimal(int(np.sum(k_channel))) / Decimal(possible_sum_per_channel)
            
            results.append({
                "page": page_num + 1,
                "c": c_coverage,
                "m": m_coverage,
                "y": y_coverage,
                "k": k_coverage
            })
            
        return results
