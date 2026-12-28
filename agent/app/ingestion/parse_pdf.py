from langchain_docling import DoclingLoader
from docling.datamodel.pipeline_options import PdfPipelineOptions, TableFormerMode
from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.datamodel.base_models import InputFormat
from docling_core.transforms.chunker.hybrid_chunker import HybridChunker
from langchain_docling.loader import ExportType

class Parser:
    def __init__(self):
        # Source: https://docling-project.github.io/docling/usage/advanced_options/#control-pdf-table-extraction-options
        pdf_pipeline_option = PdfPipelineOptions(
            do_ocr = False,
            do_table_structure = True
        )

        pdf_pipeline_option.table_structure_options.mode = TableFormerMode.ACCURATE

        # Source: https://docling-project.github.io/docling/usage/advanced_options/#use-visible-pdf-rules-for-reading-order
        self.converter = DocumentConverter(
            format_options = {
                InputFormat.PDF : PdfFormatOption(pdf_pipeline_option = pdf_pipeline_option)
            }
        )

        # Source: https://docling-project.github.io/docling/_generated/examples/hybrid_chunking/#configuring-tokenization
        self.chunker = HybridChunker(
            max_tokens = 1000,
            merge_peers = True
        )


    def load_pdf(self, file_path):
        loader = DoclingLoader(
            file_path = file_path,
            converter = self.converter,
            chunker = self.chunker,
            export_type = ExportType.DOC_CHUNKS
        )
        pdf_documents = loader.load()
        return pdf_documents