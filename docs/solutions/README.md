# 第六版全书双语题解 / Worked Solutions · RMFI 6e

[逐题核对 / Review](audit.html)　·　[打开题库 / Reader](index.html)　·　[打印版 / PDF](../pdf/Hull-RMFI-6e-solutions.pdf)　·　[纯文本 / Markdown](solutions.md)　·　[24 周计划 / Study plan](../index.html)　·　[9.18 Excel](9.18.xlsx)

John C. Hull, *Risk Management and Financial Institutions*, 6th edition. 本学习资料独立编写，覆盖 1–29 章共 481 题。第 30 章没有编号练习。371 道 Practice 题已对照书末答案，110 道 Further 题提供独立参考解。模拟与讨论题允许不同的合理解法，监管题按题设框架作答。

An independent companion to the sixth edition. It covers 371 Practice exercises checked against the book’s key and 110 Further questions solved independently. Chapter 30 has no numbered exercises. Simulation results and discussion answers can vary. Regulatory questions use the framework in the text.

## 怎么学 / How to study

1. 在学习指南点每周练习题号，或在题库选择「计划选题」，可找到 72 道主线练习。收起答案，读原题，先写下谁持有什么头寸、风险来自哪里、计算单位和时间窗口。
2. 独立完成后，对照中文结论、推导和棕色提示。再切换到 English，尽量脱稿说出结论成立的条件。标星记下做错的题，下一周重做。收藏与语言设置只保存在本机允许本地存储的浏览器中。
3. 「口径核对」包括舍入、计算差异、题目缺少条件和不同假设，不代表全部是教材错误。例如第 12.4(b) 题要先确定平均几个损失，第 16.8 题要先核对压力权重，第 25.5 题要分清附加额、风险加权资产和资本。
4. 首次点击教材链接时，选择本机第六版 PDF。只在当前标签页使用，文件不会上传。

Start with the 72 questions linked from the weekly plan. Hide the solutions, identify the position and source of risk, then state units and time horizon before computing. Explain your result in the other language and mark mistakes with ☆. Bookmarks and language settings are local to browsers that permit storage. “Check” covers assumptions, rounding and discrepancies. It does not always indicate an error.

Select your own PDF on first use in each tab. The browser opens it locally. Links add 28 to printed page numbers.

## 复算 / Reproducing selected numerical work

题库、图表及 PDF 均可离线阅读，不要求配置 Python。复算示例按题号或章号编排，只覆盖需要数值实验和部分容易算错的题。进入本文件所在的 solutions 文件夹，在独立的 Python 3 环境内运行下列命令。脚本只读取本地数据，未使用 Excel 宏。图形脚本会在工作目录或 code 文件夹中写入 SVG，已生成的图另存于 figures。

Reading requires no Python setup. To reproduce selected exercises, open a terminal in this solutions directory. Use an isolated Python environment with the packages listed below. The calculations use local data and do not run spreadsheet macros. Optional drawing scripts write SVG files to the current directory or code. The reader uses the exhibits already supplied.

```sh
python3 -m pip install -r requirements.txt
python3 code/markets.py
python3 code/c14.py
python3 code/c15.py
python3 code/c16.py
python3 code/c17.py
python3 code/c18.py
python3 code/c19.py
python3 code/advanced.py
```

| 文件 / File | 复算内容 / Focus |
|---|---|
| code/markets.py | 8、9、12、13 章。EWMA、GARCH、Copula、历史模拟与极值建模。第 12、13 章损失单位为千美元。 / Market data, dependence and risk measures. Chapters 12–13 use USD thousands. |
| code/c14.py – code/c19.py | 久期与凸性、期权敏感度、压力情景、违约率、CVA 与评级迁移。 / Duration, convexity, Greeks, stress scenarios, default probabilities, valuation adjustments and transition matrices. |
| code/advanced.py | 20.11、20.13–14、20.16–17、21.5、21.15、24.6、24.9–10、25.17–18、25.22、27.7 和第 28 章多项资本计算。 / Frequency and severity, optimal liquidation, the rail swap, IRB, stressed ES and economic capital. |
| 9.18.xlsx | 两组 5,000 对固定样本，原生 Excel 散点图与共同尾部计数。公式更改随样本更新，随机样本不随打开文件重抽。 / Two fixed sets of 5,000 pairs, Excel scatter charts and tail counts. Edit sample values to update the counts. Opening the workbook does not resample. |
| code/diagrams.py · code/plots.py · code/c19.py --svg · code/exhibits.py | 可选。重建共 19 幅图表。 / Optional chart and matrix generators. |

第 19 章以六版表 19.1 为准。第 20 章采用正文频率和损失幅度设定。[配套原表](../materials/OPRISKSIMULATION.xls) 每年列 10 笔，配套 Python 代码可模拟更多笔。第 24.9 题用固定种子分别计算“合约最初四年”和“优惠期结束后从 4% 起算四年”两种口径。后者属于额外的敏感性分析。第 27.7 题同时展示 6.25 个尾部观测的比例加权和整数截取法。计算时保留完整精度，展示值已舍入。

Chapter 19 uses Table 19.1 from the sixth edition. Chapter 20 uses the text’s severity and frequency inputs. The original worksheet includes ten loss slots per year. The Python model simulates the full count. For 24.9 the primary horizon is the first four contract years. A second simulation starts after the teaser with a new 4% rate. Problem 27.7 compares fractional and whole-observation tails. Numerical fits can vary slightly by library version.

## 数据来源 / Data provenance

© John C. Hull, [John C. Hull Supplementary Textbook Resources, maintained by Rotman FinHub](https://github.com/rotmanfinhub/john-hull-textbook-resources), [sixth-edition collection](https://github.com/rotmanfinhub/john-hull-textbook-resources/tree/main/Risk%20Management%20and%20Financial%20Institutions%2C%206th%20Edition). Except where otherwise indicated, [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [archived license](../materials/LICENSE.md). Attribution and noncommercial use apply to these teaching resources.

../materials 目录中的五个原始 Excel 文件保留原内容。indices_usd.csv 来自 Ch12_6e_Historical Simulation Calcs.xlsx 的 1. Data 表 B、D、H、L、P 列第 4–504 行。转换日期格式、统一列名并保留美元指数值，移除公式。计算、图表及 9.18.xlsx 为配套重建。原书与用户本地 PDF 预览不适用上述配套教具的开放许可。

The five data workbooks are unchanged. The CSV contains 501 dates and USD index levels from B, D, H, L and P in rows 4–504 of the “1. Data” sheet in the chapter 12 workbook. Dates and headings were standardized and formulas replaced by values. The calculations, exhibits and exercise 9.18 workbook were prepared for this guide. The supplementary materials’ license does not extend to the textbook or its private previews.
