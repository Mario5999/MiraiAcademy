$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
xelatex -interaction=nonstopmode -halt-on-error main.tex
if ($LASTEXITCODE -ne 0) { throw 'XeLaTeX failed on the first pass.' }
biber main
if ($LASTEXITCODE -ne 0) { throw 'Biber failed while generating references.' }
xelatex -interaction=nonstopmode -halt-on-error main.tex
if ($LASTEXITCODE -ne 0) { throw 'XeLaTeX failed on the second pass.' }
xelatex -interaction=nonstopmode -halt-on-error main.tex
if ($LASTEXITCODE -ne 0) { throw 'XeLaTeX failed on the third pass.' }
Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'main.pdf') -Destination (Join-Path $PSScriptRoot '..\Informe_Final_MiraiAcademy_v5.pdf') -Force
