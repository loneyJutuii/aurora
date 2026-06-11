# Aurora Phase 4：前端页面

> **日期**：2026.6.7
> **目标**：4 个前端页面全部完成，完整可用

---

## 要写的页面

| 页面 | 路由 | 说明 |
|------|------|------|
| Dashboard | `/` | 已写完，显示文档数、chunk 数统计 |
| Chat | `/chat` | 对话界面，流式显示回答 |
| Knowledge | `/knowledge` | 上传文档、查看文档列表 |
| Settings | `/settings` | 模型配置（预留） |

## 本次要写的文件

```
frontend/
├── app/
│   ├── chat/
│   │   └── page.tsx      ← 对话页面（新建）
│   ├── knowledge/
│   │   └── page.tsx      ← 文档管理页面（新建）
│   └── settings/
│       └── page.tsx      ← 设置页面（新建）
└── lib/
    └── api.ts            ← 后端 API 封装（新建）
```
