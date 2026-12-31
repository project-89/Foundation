#!/usr/bin/env python3
"""Deterministic PDF builder for LP-01 (main.pdf) and the Michael Levin Executive
Briefing Dossier (LEVIN_BRIEFING_DOSSIER.pdf).

Pure Python stdlib invoking local pdflatex/bibtex and pandoc/xelatex.
Verifies zero workstation path leaks in both output PDF binaries.
"""

from __future__ import annotations

import pathlib
import subprocess
import sys
import tempfile

PAPER_DIR = pathlib.Path(__file__).resolve().parent

DOSSIER_HEADER = r"""
\usepackage{booktabs}
\usepackage{longtable}
\usepackage{array}
\usepackage{xcolor}
\usepackage{microtype}
\AtBeginDocument{\hypersetup{
  colorlinks=true,
  linkcolor=blue!55!black,
  urlcolor=blue!55!black,
  pdftitle={Ingressing the Platonic Manifold: A 15-Minute Technical Briefing Dossier for Michael Levin},
  pdfauthor={Coherence Lattice Research Program},
  pdfcreator={Pandoc/XeLaTeX},
  pdfproducer={XeTeX}
}}
\sloppy
\setlength{\emergencystretch}{4em}
\renewcommand{\arraystretch}{1.15}
\let\oldtexttt\texttt
\renewcommand{\texttt}[1]{\oldtexttt{\scriptsize #1}}
"""

LUA_FILTER = r"""
local unicode_math = {
  ["→"] = "$\\rightarrow$",
  ["↔"] = "$\\leftrightarrow$",
  ["≤"] = "$\\le$",
  ["≥"] = "$\\ge$",
  ["≠"] = "$\\neq$",
  ["≈"] = "$\\approx$",
  ["×"] = "$\\times$",
  ["⊙"] = "$\\odot$",
  ["±"] = "$\\pm$",
  ["−"] = "$-$",
  ["∈"] = "$\\in$",
  ["⊆"] = "$\\subseteq$",
  ["∧"] = "$\\land$",
}

function Str(el)
  local s = el.text
  local changed = false
  for k, v in pairs(unicode_math) do
    if s:find(k, 1, true) then
      changed = true
      break
    end
  end
  if not changed then
    return el
  end
  -- Split string preserving unicode math symbols as RawInline latex
  local inlines = {}
  local buf = ""
  local i = 1
  while i <= #s do
    local matched = false
    for k, v in pairs(unicode_math) do
      if s:sub(i, i + #k - 1) == k then
        if #buf > 0 then
          table.insert(inlines, pandoc.Str(buf))
          buf = ""
        end
        table.insert(inlines, pandoc.RawInline("latex", v))
        i = i + #k
        matched = true
        break
      end
    end
    if not matched then
      buf = buf .. s:sub(i, i)
      i = i + 1
    end
  end
  if #buf > 0 then
    table.insert(inlines, pandoc.Str(buf))
  end
  return inlines
end

function Code(el)
  local s = el.text
  local out = {}
  local run = 0
  local i = 1
  while i <= #s do
    local matched = false
    for k, v in pairs(unicode_math) do
      if s:sub(i, i + #k - 1) == k then
        table.insert(out, v)
        i = i + #k
        run = 0
        matched = true
        break
      end
    end
    if not matched then
      local c = s:sub(i, i)
      local esc = c
      if c == "\\" then esc = "\\textbackslash{}"
      elseif c == "_" then esc = "\\_\\allowbreak{}"
      elseif c == "#" then esc = "\\#"
      elseif c == "%" then esc = "\\%"
      elseif c == "&" then esc = "\\&"
      elseif c == "$" then esc = "\\$"
      elseif c == "{" then esc = "\\{"
      elseif c == "}" then esc = "\\}"
      elseif c == "^" then esc = "\\^{}"
      elseif c == "~" then esc = "\\~{}"
      elseif c == "/" then esc = "/\\allowbreak{}"
      elseif c == "." then esc = ".\\allowbreak{}"
      end
      table.insert(out, esc)
      if c == "_" or c == "/" or c == "." or c == " " then
        run = 0
      else
        run = run + 1
        if #s > 18 and run >= 14 and i < #s then
          table.insert(out, "\\allowbreak{}")
          run = 0
        end
      end
      i = i + 1
    end
  end
  return pandoc.RawInline("latex", "\\texttt{" .. table.concat(out) .. "}")
end
"""


def run(cmd: list[str], cwd: pathlib.Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd, cwd=cwd, check=True, capture_output=True, encoding="utf-8", errors="replace"
    )


def check_pdf_leaks(pdf_path: pathlib.Path) -> None:
    import re as _re
    raw = pdf_path.read_bytes()
    leak_pat = _re.compile(rb"(?:/(?:Users|home)/[^/\s<>()]+|[A-Za-z]:\\+Users\\+)", _re.IGNORECASE)
    if leak_pat.search(raw):
        raise RuntimeError(f"Workstation path leak found in {pdf_path.name}")


def main() -> int:
    # 1. Compile main.tex -> main.pdf
    run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], PAPER_DIR)
    run(["bibtex", "main"], PAPER_DIR)
    run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], PAPER_DIR)
    p3 = run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], PAPER_DIR)
    warns = [
        ln for ln in p3.stdout.splitlines()
        if any(k in ln for k in ("Warning", "Overfull", "Error", "Undefined"))
    ]
    print(f"[main.pdf] warnings/overfull count: {len(warns)}")
    for w in warns[:10]:
        print("  ", w)
    for ext in ("aux", "bbl", "blg", "log", "out"):
        (PAPER_DIR / f"main.{ext}").unlink(missing_ok=True)
    check_pdf_leaks(PAPER_DIR / "main.pdf")
    print(f"[OK] main.pdf ({(PAPER_DIR / 'main.pdf').stat().st_size} bytes, 0 leaks)")

    # 2. Compile LEVIN_BRIEFING_DOSSIER.md -> LEVIN_BRIEFING_DOSSIER.pdf
    with tempfile.TemporaryDirectory() as td:
        td_path = pathlib.Path(td)
        hdr = td_path / "header.tex"
        flt = td_path / "filter.lua"
        hdr.write_text(DOSSIER_HEADER, encoding="utf-8")
        flt.write_text(LUA_FILTER, encoding="utf-8")
        res = run(
            [
                "pandoc",
                "LEVIN_BRIEFING_DOSSIER.md",
                "--from=markdown+tex_math_dollars+pipe_tables+strikeout",
                "--pdf-engine=xelatex",
                f"--lua-filter={flt}",
                "-H",
                str(hdr),
                "-V",
                "geometry:margin=0.7in",
                "-V",
                "fontsize=10pt",
                "-V",
                "mainfont=Helvetica Neue",
                "-V",
                "monofont=Menlo",
                "-o",
                "LEVIN_BRIEFING_DOSSIER.pdf",
            ],
            PAPER_DIR,
        )
        if res.stderr.strip():
            print("[LEVIN_BRIEFING_DOSSIER.pdf] stderr warnings:")
            print(res.stderr.strip())
        else:
            print("[LEVIN_BRIEFING_DOSSIER.pdf] 0 pandoc/xelatex warnings")
    check_pdf_leaks(PAPER_DIR / "LEVIN_BRIEFING_DOSSIER.pdf")
    print(
        f"[OK] LEVIN_BRIEFING_DOSSIER.pdf "
        f"({(PAPER_DIR / 'LEVIN_BRIEFING_DOSSIER.pdf').stat().st_size} bytes, 0 leaks)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
