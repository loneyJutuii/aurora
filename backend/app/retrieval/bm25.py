import math
from collections import Counter
from langchain_core.documents import Document


class BM25:
    """
    BM25 检索器：
    把知识库所有文档建成索引，根据关键词匹配度打分排序
    """

    def __init__(self):
        self.documents: list[Document] = []
        self.doc_count = 0
        self.avg_doc_len = 0.0
        self.k1 = 1.5    # BM25 参数，控制词频饱和度
        self.b = 0.75    # BM25 参数，控制文档长度的影响
        self.idf_cache = {}    # 缓存 idf 值

    def fit(self, documents: list[Document]):
        """建立 BM25 索引，传入所有文档块"""
        self.documents = documents
        self.doc_count = len(documents)

        word_counts = Counter()
        doc_lens = []

        for doc in documents:
            words = doc.page_content.split()
            doc_lens.append(len(words))
            # 统计每个词出现在多少篇文档中
            seen = set()
            for w in set(words):
                word_counts[w] += 1

        self.avg_doc_len = sum(doc_lens) / len(doc_lens) if doc_lens else 0
        self.idf_cache = {}
        for word, count in word_counts.items():
            self.idf_cache[word] = math.log(
                (self.doc_count - count + 0.5) / (count + 0.5) + 1
            )

    def search(self, query: str, k: int = 3) -> list[Document]:
        """检索与 query 最相关的 k 个文档块"""
        query_words = query.split()
        scores = []

        for doc in self.documents:
            words = doc.page_content.split()
            doc_len = len(words)
            word_freq = Counter(words)

            score = 0.0
            for word in query_words:
                freq = word_freq.get(word, 0)
                idf = self.idf_cache.get(word, 0)
                if idf > 0:
                    score += idf * (freq * (self.k1 + 1)) / (
                        freq + self.k1 * (1 - self.b + self.b * doc_len / self.avg_doc_len)
                    )
            scores.append(score)

        # 按分数排序，取 top-k
        top_indices = sorted(
            range(len(scores)), key=lambda i: scores[i], reverse=True
        )[:k]

        return [self.documents[i] for i in top_indices if scores[i] > 0]
