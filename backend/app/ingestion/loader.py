from pathlib import Path
from langchain_core.documents import Document
from langchain_community.document_loaders import (
    PyPDFLoader,
    Docx2txtLoader,
    TextLoader,
)


def load_document(file_path: str | Path) -> list[Document]:
    """
    根据文件后缀自动选加载器，返回 Document 列表。

    参数:
        file_path: 文件路径（绝对路径）
    返回:
        Document 列表，每个 Document 包含 page_content（文本）
    """
    ext = Path(file_path).suffix.lower()

    # 策略映射：后缀 → 对应的加载器
    loaders = {
        ".pdf": PyPDFLoader,
        ".docx": Docx2txtLoader,
        ".doc": Docx2txtLoader,
        ".md": TextLoader,
        ".txt": TextLoader,
    }

    loader_class = loaders.get(ext)
    if loader_class is None:
        raise ValueError(f"不支持的文件格式: {ext}，仅支持 PDF/DOCX/MD/TXT")

    # 对于 TextLoader，需要指定编码，否则中文会乱码
    if loader_class == TextLoader:
        loader = loader_class(str(file_path), encoding="utf-8")
    else:
        loader = loader_class(str(file_path))

    return loader.load()