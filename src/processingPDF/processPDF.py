import pdfplumber
import camelot
import logging
from camelot.core import Table
from typing import List, Dict, Optional
from config import DATA_PATH, DATA_EXTRACTED_PATH
from utils.clean_text import merge_lines

logging.basicConfig(level =  logging.INFO, format= '%(asctime)s - %(levelname)s - %(filename)s : %(lineno)d - %(message)s')
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

class ProcessingPDFData:
    def __init__(self):
        self.data_path = DATA_PATH

    def extract_tables(self) -> Optional[Dict[int,List[Table]]]:
        # using camelot to extract tables from PDF data
        try:
            tables = camelot.read_pdf(self.data_path, pages = 'all',flavor='lattice')
            tables_data : Dict[int,List[Table]] = {}
            for table in tables:
                if table.page not in tables_data:
                    tables_data[table.page] = []
                tables_data[table.page].append(table)
            logger.info(f"extracted {len(tables)} tables from PDf sucessfully")
            return tables_data

        except Exception as e:
            logger.error(f"error extracting tables: {e}")
            return None
            
    def extract_filter_text(self) -> List[Dict]:
        # using pdfplumber to extract and filter text without tables data extracted by camelot
        try:
            full_text =""
            with pdfplumber.open(self.data_path) as pdf:
                logger.info(f"opened PDF file successfully with {len(pdf.pages)} pages")
                tables_data = self.extract_tables()
                self.tables_data = tables_data
                for page_number, page in enumerate(pdf.pages, start = 1):
                    tables_on_page = tables_data.get(page_number, []) if tables_data else []

                    if not tables_on_page:
                        page_text = merge_lines(page.extract_text())
                        full_text += page_text 
                    
                    else:
                        base = page.height
                        bbox_list = []
                        for table in tables_on_page:
                            x1,y1,x2,y2 = table._bbox
                            bbox_list.append((x1,base -y2, x2, base -y1))
                        
                        # function to filter text not in tabel
                        def not_in_bbox(obj):
                            for bbox in bbox_list:
                                x1, y1, x2, y2 = bbox
                                if x1 <= obj['x0'] <= x2 and y1 <= obj['top'] <= y2 :
                                    return False
                            return True
                                
                        filtered_page = page.filter(not_in_bbox)
                        filtered_text = filtered_page.extract_text()
                        filtered_text = merge_lines(filtered_text)

                        full_text += filtered_text + "\n\n"
                        for table in tables_on_page:
                            full_text += table.df.to_markdown(index= False) + "\n\n"
                
                with open(DATA_EXTRACTED_PATH, "w", encoding="utf-8") as f:
                    f.write(full_text)
                logger.info("save extracted full text to file successfully")

        except Exception as e:
            logger.error(f"error extracting PDF with pdfplumber : {e}")
        
    

        
# if __name__ == "__main__":
#     processor = ProcessingPDFData()
#     processor.extract_filter_text()





                 

                





