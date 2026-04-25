import logging
from typing import Optional

from deps_document_layout.model import (
    DocumentLayout,
    DocumentLayoutFactory,
    ParsingFeature,
)
from deps_parsable.domain.interfaces import IDocumentParser
from deps_parsable.infrastructure.proxies import (
    DocumentProxy,
    FileStorageProxy,
    UnifierProxy,
)

__all__ = ["DocumentParser"]


class DocumentParser(IDocumentParser):
    def __init__(self, unifier: UnifierProxy, storage: FileStorageProxy, document: DocumentProxy) -> None:
        self._unifier = unifier
        self._storage = storage
        self._document = document
        self._name = "{{ cookiecutter.document_type }}"
        self._logger = logging.getLogger(self.__class__.__name__)

    @property
    def name(self) -> str:
        return self._name

    def parse(
        self,
        document_id: int,
        tenant_id: str,
        features: set[ParsingFeature],
        language: Optional[str] = None,
    ) -> DocumentLayout:
        self._logger.info("Start parsing document %s with features: %s", document_id, features)

        layout = DocumentLayoutFactory.make_document_layout(tenant_id, str(document_id))
        unified_data = self._unifier.find_unified_data_by_document_id(document_id)
        preprocessed_images = self._unifier.get_preprocessed_images(document_id)
        document_detail = self._document.get_document_detail(document_id)
        original_file = self._document.find_document_original_file(document_id)

        if preprocessed_images:
            for image in preprocessed_images:
                document_content = self._storage.download_content(image.blob_name)

            layout.update_parsing_features(self.parsing_type, features)

            self._logger.info("Parsing finished successfully.")
            return layout

        raise RuntimeError(f"Can't parse document {document_id}. No preprocessed images.")
