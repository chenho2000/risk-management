# Risk management · 风险管理与金融机构

[**Open the learning dashboard**](https://chenho2000.github.io/risk-management/) · [双语题解 / Worked solutions](https://chenho2000.github.io/risk-management/solutions/) · [Exercise review](https://chenho2000.github.io/risk-management/solutions/audit.html)

An independent study companion to John C. Hull’s *Risk Management and Financial Institutions*, sixth edition. The Chinese dashboard organizes 24 weeks of reading, lectures and practice at 5–7 hours per week. The bilingual reader covers 371 practice exercises and 110 further questions.

从每周学习单进入教材页、公开课和习题。先收起题解自测，再切换中英文复述推导。教材链接会提示选择本机第六版 PDF，文件留在本机。学习进度和笔记保存在浏览器中，换设备前请导出笔记。

## Using the dashboard

- Select a weekly time budget, then open a week. The exercises link directly to worked solutions.
- On the first textbook link in a tab, choose your own PDF. The page links assume 28 pages of front matter. The book stays on your device. Allow new tabs for the reader if needed.
- Progress, notes, and starred exercises are browser-local. The hosted dashboard starts separately from any offline copy. Export your notes before changing browsers or clearing site data.
- [Printable plan](docs/pdf/Hull-RMFI-6e-24weeks.pdf) · [Printable solutions](docs/pdf/Hull-RMFI-6e-solutions.pdf) · [Python lab](docs/lab/README.md) · [Reproduction guide](docs/solutions/README.md)

## Repository map

| Path | Contents |
| --- | --- |
| `docs/index.html` | Weekly learning dashboard |
| `docs/assets/` | Shared PDF opener and page-specific JavaScript and CSS |
| `docs/solutions/` | Bilingual reader, review, figures, workbook and calculation scripts |
| `docs/lab/` | Portfolio experiment and shared USD index series |
| `docs/materials/` | Author’s teaching files, source manifest and license |
| `docs/pdf/` | Printable study companions |
| `scripts/check.py` | Static site and archived file checks |

## Development and deployment

From the repository root, run the checks and start a local preview with Python 3.

```sh
python3 scripts/check.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

Open [localhost:8000](http://localhost:8000/). The site is plain HTML, CSS and JavaScript. GitHub Pages publishes `main` → `/docs` with Jekyll disabled. Use relative links so the project path works. Run the checks before pushing. The numerical exercises have [separate dependencies](docs/solutions/requirements.txt).

Keep private copies of the textbook, offline exports, notes, and build intermediates outside `docs/`. Root PDFs, `output/`, `tmp/` and `private/` are ignored. Everything tracked in this repository is public.

## Credits

The [supplementary materials](docs/materials/来源.txt) are © John C. Hull, archived by [Rotman FinHub](https://github.com/rotmanfinhub/john-hull-textbook-resources) and licensed [CC BY-NC 4.0](docs/materials/LICENSE.md) unless otherwise noted. See the [data transformation notes](docs/lab/README.md). For noncommercial study. The textbook and scanned exercise previews are excluded. Independent solutions are unofficial, and regulatory exercises follow the book’s historical assumptions.
