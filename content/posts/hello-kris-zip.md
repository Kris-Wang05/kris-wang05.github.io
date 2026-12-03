---
title: "写在 kris.zip 启程之前"
date: 2026-12-02T15:00:00+08:00
draft: false
tags: ["meta", "writing", "tech"]
summary: "为什么在信息流和算法推荐时代，仍然需要一座冷静、克制、完全属于自己的个人网站。"
math: true
ShowToc: true
---

社交平台擅长分发，但不擅长沉淀。推特（X）和小红书的界面、字数、排序逻辑都在不断催促你给出即时的情绪反馈；而真正值得反复推敲的想法，往往需要一块安静、可控、没有信息流干扰的白纸。

这就是建立 **kris.zip** 的原因：先用长文把思考压缩、归档、反复修订，形成自己的母本；未来需要公开交流时，再从这里拆解出切片去其他平台分发。

## 为什么是 `tech, nature and art`

这三个词大致构成了我观察世界的三条坐标轴：

- **Tech**：关注底层原理、模型机制与真实世界的工程约束，而不是追逐表层热词。
- **Nature**：保持对物理世界、能源系统与自然规律的敬畏，技术终究要落回现实世界。
- **Art**：在绝对理性之外，保留对形式、克制与个人审美的敏感度。

> 冷静的排版负责承载逻辑，留白负责承载思考的余韵。

## 排版与公式测试

博客默认开启了 KaTeX 数学公式与代码高亮支持，方便直接把日常研究笔记转化为公开文章。

行内公式示例：当系统的边际成本满足 $MC(q) = \frac{\partial C(q)}{\partial q}$ 时，均衡条件可写为：

$$
\min_{\theta} \; \mathbb{E}_{(x, y) \sim \mathcal{D}} \left[ \mathcal{L}\big(f_\theta(x), y\big) \right] + \lambda \|\theta\|_2^2
$$

代码块示例：

```python
def archive_thought(topic: str, clarity: float) -> str:
    status = "publish" if clarity >= 0.8 else "refine"
    return f"kris.zip :: [{topic}] -> {status}"
```

## 下一步

接下来这里会以低频但扎实的方式更新，不设日更 KPI，只写自己三年后依然愿意回看的东西。旧文也会随认知更新持续修订。
