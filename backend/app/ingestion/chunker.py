import re
from itertools import groupby
from pathlib import Path

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


def chunk_document(doc: Document, file_path: str | Path) -> list[Document]:
    """
    根据文件类型选择切分策略。

    参数:
        doc: 从 Loader 得到的 Document 对象
        file_path: 原文件路径（用于判断格式和后处理）
    返回:
        切分后的 Document 列表
    """
    ext = Path(file_path).suffix.lower()

    if ext == ".md":
        return _chunk_markdown(doc, file_path)
    else:
        return _chunk_generic(doc, file_path)


def _chunk_markdown(doc: Document, file_path: str | Path) -> list[Document]:
    """
    Markdown 层级感知切分：
    - H1（# 标题）视为大章节分隔
    - H2/H3（## / ### 标题）视为切分点，每个主题一个 chunk
    - 文件开头的无标题内容视为前言
    """
    content = doc.page_content
    lines = content.split("\n")

    chunks = []
    current_section = "前言"
    current_lines = []
    is_first = True

    for line in lines:
        # 匹配 H2 或 H3 标题（作为切分点）
        h_match = re.match(r"^#{2,3}\s+(.+)$", line)
        # 匹配 H1 标题（更新所属章节）
        h1_match = re.match(r"^#\s+(.+)$", line) if not re.match(r"^##", line) else None

        if h_match and not is_first:
            # 遇到 H2/H3：保存当前块，开始新块
            if current_lines:
                text = "\n".join(current_lines).strip()
                if text:
                    chunks.append(Document(
                        page_content=text,
                        metadata={"section": current_section, "source": str(file_path)},
                    ))
            current_section = h_match.group(1).strip()
            current_lines = [line]
        elif h1_match:
            # H1 只更新章节名，不触发切分
            current_section = h1_match.group(1).strip()
            current_lines.append(line)
        else:
            current_lines.append(line)
        is_first = False

    # 保存最后一个块
    if current_lines:
        text = "\n".join(current_lines).strip()
        if text:
            chunks.append(Document(
                page_content=text,
                metadata={"section": current_section, "source": str(file_path)},
            ))

    # 过滤掉过短的块
    result = [c for c in chunks if len(c.page_content) > 20]
    return result if result else chunks


def _chunk_generic(doc: Document, file_path: str | Path) -> list[Document]:
    """
    通用递归字符切分：
    - 按 \n\n（段落）优先切
    - 块太大时再按句子（。）切
    - 相邻块之间有重叠（overlap），避免上下文断裂
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
        separators=["\n\n", "\n", "。", "！", "？", " ", ""],
    )
    chunks = splitter.split_documents([doc])
    for c in chunks:
        c.metadata["source"] = str(file_path)
    return chunks