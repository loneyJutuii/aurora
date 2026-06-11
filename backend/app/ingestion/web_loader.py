import requests
from bs4 import BeautifulSoup
from langchain_core.documents import Document


def load_webpage(url: str) -> list[Document]:
    """
    抓取网页内容并提取正文，返回 Document 列表。

    参数:
        url: 网页地址
    返回:
        包含一个 Document 的列表，page_content 为网页正文文本
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                      "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # 移除 script、style、nav、footer、header 等非正文元素
    for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
        tag.decompose()

    # 提取纯文本
    text = soup.get_text(separator="\n", strip=True)

    # 过滤过短的行，保留正文段落
    lines = [line.strip() for line in text.split("\n") if len(line.strip()) > 20]
    clean_text = "\n".join(lines)

    if not clean_text:
        raise ValueError("无法从该网页提取到有效内容")

    doc = Document(
        page_content=clean_text,
        metadata={"source": url, "type": "webpage"},
    )

    return [doc]
