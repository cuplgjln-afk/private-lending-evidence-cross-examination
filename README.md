# 民间借贷纠纷举证质证要点 Skill

面向中国大陆民间借贷纠纷的 Codex Skill，用于根据案情和诉讼角色生成举证清单、质证意见、证据缺口与补强方案。

## 适用范围

- 借贷合意与合同成立
- 款项交付与资金来源
- 借款本金、利息与其他费用
- 还款、抵销、免除与债务消灭
- 担保与保证责任
- 夫妻共同债务
- 虚假诉讼与非法借贷识别
- 诉讼时效与执行程序
- 网络借贷与新型借贷模式
- 涉外借贷与特殊主体

## 主要输出

- 案件画像与争议焦点
- 按优先级排列的证据清单
- 真实性、合法性、关联性和证明力质证矩阵
- 本金、利息、费用和还款核算口径
- 证据缺口与补强路径
- 庭审发问或质证提纲
- 经官方来源核验的法律依据与核验日期
- 虚假诉讼、非法借贷及执行风险提示

## 安装

将仓库克隆或下载到 Codex skills 目录：

```bash
git clone https://github.com/cuplgjln-afk/private-lending-evidence-cross-examination.git \
  ~/.codex/skills/private-lending-evidence-cross-examination
```

重新启动 Codex 或开启新会话后即可使用。

## 调用示例

```text
使用 $private-lending-evidence-cross-examination，根据以下案情为原告制作举证清单和对被告证据的质证意见：……
```

```text
使用 $private-lending-evidence-cross-examination，审查这组银行流水、借条和微信记录能否形成完整的借款交付证据链。
```

## 目录结构

```text
private-lending-evidence-cross-examination/
├── SKILL.md
├── README.md
├── LICENSE
├── NOTICE
├── agents/
│   └── openai.yaml
└── references/
    ├── evidence-framework.md
    └── source-material-ocr.md
```

- `SKILL.md`：技能触发说明、分析流程与交付规范。
- `evidence-framework.md`：民间借贷争议模块和证据链框架。
- `source-material-ocr.md`：三批诉讼经验资料合并后的 OCR 参考文本。

## 资料与法律核验

OCR 参考资料来源于律师诉讼经验积累，文本可能存在错字、漏字或表格串行，不得作为已核验法条使用。

涉及法条、司法解释、LPR、利率上限、日期、金额、案号或主体名称时，应结合案件原始材料，并通过最高人民法院、全国人大、中国人民银行等官方来源重新核验。

本项目用于辅助整理法律工作材料，不替代执业律师结合案件原件作出的专业判断，也不承诺任何裁判结果。

## 按批次、页码及行号检索

在仓库根目录用 Python 3.9 或以上运行，无需安装依赖。

```sh
python3 search_ocr.py 银行流水
python3 -m unittest -v
```

每条结果对应原文一行。三批资料均从第 1 页开始，复核时请同时记录批次和行号。断行、错字或空格会影响命中，建议拆分关键词并回看前后文。检索只定位材料，无法判断内容是否真实或法律是否有效。

项目改动按[实证验收标准](ACCEPTANCE.md)复核。

## License

[MIT License](LICENSE)
