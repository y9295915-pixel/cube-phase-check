# Cube Phase Check · v1.0.0

离线分析 csTimer 多阶段 CSV，支持 4–7 阶魔方的 Yau、Reduction 与 Hoya。解压后用现代浏览器打开 index.html，选择 demo.csv、4×4、Yau，确认实际计时顺序后点击分析。无需安装或联网。

Offline browser tool inspired by [BigCubesSplits #1](https://github.com/loltreeman/BigCubesSplits/issues/1). Open index.html, choose a csTimer multiphase CSV, select puzzle size and method, check the phase order and click the analysis button. The interface is in Chinese. No file upload, account or persistent storage. This standalone page does not modify the upstream site.

## 示例 / Example

demo.csv 是模拟数据。两次有效成绩的分段均值为 7、8、9、5、12、20 秒，平均净用时 61 秒。第一段占 11.48%。一次 DNF 不计入。切换解法或顺序后重新分析。

The synthetic 4×4 Yau example includes two accepted solves and one DNF. Expect 61 seconds mean raw time. Columns show phase, mean seconds, fastest seconds and share of all raw time. A trailing + marks a total already penalized by two seconds. The penalty is excluded from phase statistics. Skipped entries are numbered by data record, starting at 1.

## 边界 / Limits

- 仅支持 UTF-8 分号 CSV，最大 8 MiB。表头为 No.;Time;Comment;Scramble;Date;P.1;P.2 等。用秒或分:秒，小数点最多三位。请分开导出不同阶数、解法或顺序的记录。列数相同也可能含义不同，工具无法识别混合训练。
- Use one puzzle, method and phase layout per file. Confirm every label manually. Supported times are seconds or minutes:seconds with up to three decimal places. Zero, missing, invalid, extra or inconsistent phases and DNF are excluded. Unclosed CSV quotes stop parsing. Precision tolerance accounts for csTimer truncating each phase to centiseconds.
- Reduction 可合并或拆分 Edges，Hoya 可合并或拆分 F4C，5–7 阶 Yau 可合并或拆分 L9E。仅显示分析结果，未实现向其他网站自动写入。

## 验证 / Verification

v1.0.0 首次发布。运行页面无需 Python。开发测试使用 Python 3.10+、Playwright 和本机 Microsoft Edge。

~~~sh
python -m pip install playwright
python verify.py
~~~

Offline checks cover file selection, quoted fields, DNF, penalties, time validation, phase alternatives and mobile width. Separately tested synthetic times with [csTimer exportCSV](https://github.com/cs0x7f/cstimer/blob/46fcae9dfd27a6ba1461a259b8a0c8a3e0b69db0/src/js/stats/stats.js) and its original time formatter in an isolated harness. The six means entered into [BigCubesSplits](https://github.com/loltreeman/BigCubesSplits/blob/f4dbd046647075697e02c563cbf47f82d3c7cb38/scripts/splits.js) summed to 61.00 seconds. No personal solves tested or bundled.

MIT. Independent implementation. No upstream source code bundled.
