# paper_build.ps1 - build the review paper docx from a marked-up UTF-8 text file with Word COM,
# then save page images (PNG) and a layout log next to the output. No PDF is made.
#
# Markup (one item per line; any other non-empty line is a body paragraph):
#   @title <text>          title
#   @sub <text>            subtitle
#   @info <text>           small gray line under the title (date etc.)
#   @abstract <text>       abstract box (one paragraph per @abstract line)
#   @h1 <text>             section heading, e.g. "@h1 1. ..."
#   @fig <path> [| <cm>]   picture, path relative to -Base, default width 16 cm
#   @figcap <text>         figure caption (put it after @fig)
#   @tabcap <text>         table caption (put it before @table)
#   @table <path> [| <cm list>]  table from a tab-separated txt (lines starting with @ are skipped,
#                          first row is the header); optional column widths in cm, comma separated
#   @tabnote <text>        note under a table
#   @code ... @endcode     code block, lines kept as is
#   @refs <heading>        reference list heading; following lines "[n] ..." are references
#   @pagebreak             page break
#   `text` inside a paragraph is set in the mono font.
#
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File tools\paper_build.ps1 -Body <txt> -Out <docx> [-Base <dir>]
#   [-BodyPt 10] [-LineMult 1.3] [-Dpi 110]
# Output: <docx>, page PNGs <out dir>\page<N>.png and <out dir>\build_log.txt.
param(
    [Parameter(Mandatory = $true)][string]$Body,
    [Parameter(Mandatory = $true)][string]$Out,
    [string]$Base = '',
    [double]$BodyPt = 10.0,
    [double]$LineMult = 1.3,
    [double]$LinePt = 0,          # exact body line height in pt (0 = use LineMult)
    [string]$AsciiFont = '',      # Latin font for body text ('' = same as BodyFont)
    [int]$Dpi = 110,
    [double]$MarginTopCm = 2.0,
    [double]$MarginBottomCm = 2.0,
    [double]$MarginSideCm = 2.2,
    [string]$BodyFont = 'NanumMyeongjo',
    [string]$SansFont = 'Malgun Gothic',
    [string]$MonoFont = 'Consolas',
    [string]$PagePrefix = 'page'
)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
function Full([string]$p) { return $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($p) }
$Body = Full $Body; $Out = Full $Out
if ($Base -eq '') { $Base = Split-Path -Parent $Body } else { $Base = Full $Base }
$outDir = Split-Path -Parent $Out
if (-not (Test-Path -LiteralPath $outDir)) { New-Item -ItemType Directory -Force -Path $outDir | Out-Null }
$logPath = Join-Path $outDir 'build_log.txt'
$L = New-Object System.Collections.Generic.List[string]
function Log([string]$s) { $L.Add($s) }
function Save-Log { [IO.File]::WriteAllLines($logPath, $L, (New-Object Text.UTF8Encoding($true))) }
function Cm([double]$cm) { return $cm * 72.0 / 2.54 }
function ToCm([double]$pt) { return [Math]::Round($pt * 2.54 / 72.0, 2) }
$GRAY = 0x595959; $LGRAY = 0x7F7F7F; $SHADE = 0xF2F2F2

function Start-MyWord {
    $before = @(Get-Process WINWORD -ErrorAction SilentlyContinue | ForEach-Object { $_.Id })
    $w = New-Object -ComObject Word.Application
    Start-Sleep -Milliseconds 500
    $after = @(Get-Process WINWORD -ErrorAction SilentlyContinue | ForEach-Object { $_.Id })
    $new = @($after | Where-Object { $before -notcontains $_ })
    if ($new.Count -ne 1 -or $w.Documents.Count -ne 0) {
        [void][Runtime.InteropServices.Marshal]::ReleaseComObject($w)
        throw 'could not identify a new Word process (may have attached to the user Word); stopped'
    }
    $w.Visible = $false; $w.DisplayAlerts = 0; $w.AutomationSecurity = 3
    return @($w, $new[0])
}
function Stop-MyWord($w, [int]$procId) {
    try { $w.Quit() } catch { }
    try { [void][Runtime.InteropServices.Marshal]::ReleaseComObject($w) } catch { }
    [GC]::Collect(); [GC]::WaitForPendingFinalizers()
    for ($k = 0; $k -lt 40; $k++) { if (-not (Get-Process -Id $procId -ErrorAction SilentlyContinue)) { return 'closed' }; Start-Sleep -Milliseconds 250 }
    Stop-Process -Id $procId -Force -ErrorAction SilentlyContinue
    return 'killed own pid'
}

# ---------- read the marked-up text ----------
$raw = [IO.File]::ReadAllLines($Body, [Text.Encoding]::UTF8)
$items = New-Object System.Collections.Generic.List[object]
$inCode = $false; $code = $null; $inRefs = $false
foreach ($line0 in $raw) {
    $line = $line0.TrimEnd()
    if ($inCode) {
        if ($line -eq '@endcode') { $items.Add(@{ k = 'code'; t = $code }); $inCode = $false; continue }
        $code.Add($line0); continue
    }
    if ($line -eq '') { continue }
    if ($line -eq '@code') { $inCode = $true; $code = New-Object System.Collections.Generic.List[string]; continue }
    if ($line -eq '@pagebreak') { $items.Add(@{ k = 'pagebreak'; t = '' }); continue }
    $m = [regex]::Match($line, '^@(title|sub|info|abstract|h1|fig|figcap|tabcap|table|tabnote|refs)\s+(.*)$')
    if ($m.Success) {
        $k = $m.Groups[1].Value; $t = $m.Groups[2].Value
        if ($k -eq 'refs') { $inRefs = $true }
        $items.Add(@{ k = $k; t = $t }); continue
    }
    if ($line.StartsWith('@')) { throw ('unknown marker: ' + $line) }
    if ($inRefs) { $items.Add(@{ k = 'ref'; t = $line }) } else { $items.Add(@{ k = 'p'; t = $line }) }
}
Log ('items: {0}' -f $items.Count)

# ---------- build ----------
$wp = Start-MyWord; $wd = $wp[0]; $wdPid = $wp[1]
$pages = 0
try {
    $doc = $wd.Documents.Add()
    $ps = $doc.PageSetup
    $ps.PageWidth = Cm 21.0; $ps.PageHeight = Cm 29.7
    $ps.TopMargin = Cm $MarginTopCm; $ps.BottomMargin = Cm $MarginBottomCm
    $ps.LeftMargin = Cm $MarginSideCm; $ps.RightMargin = Cm $MarginSideCm
    $ps.FooterDistance = Cm 1.0; $ps.HeaderDistance = Cm 1.0
    try { $ps.LayoutMode = 0 } catch { }
    $textW = $ps.PageWidth - $ps.LeftMargin - $ps.RightMargin

    # Word takes some Korean fonts for East Asian text only under their Korean family name (built from char codes: this file has no BOM)
    $KoName = @{
        'NanumMyeongjo'    = -join ([char]0xB098, [char]0xB214, [char]0xBA85, [char]0xC870)
        'NanumGothic'      = -join ([char]0xB098, [char]0xB214, [char]0xACE0, [char]0xB515)
        'NanumBarunGothic' = -join ([char]0xB098, [char]0xB214, [char]0xBC14, [char]0xB978, [char]0xACE0, [char]0xB515)
        'Batang'           = -join ([char]0xBC14, [char]0xD0D5)
        'Dotum'            = -join ([char]0xB3CB, [char]0xC6C0)
    }
    function Set-FarEast($fontObj, [string]$font) {
        $fe = $font; if ($font -eq $MonoFont) { $fe = $SansFont }    # Consolas is not an East Asian font
        try { $fontObj.NameFarEast = $fe } catch { if ($KoName.ContainsKey($fe)) { $fontObj.NameFarEast = $KoName[$fe] } else { throw } }
    }
    function New-Style([string]$name, [string]$font, [double]$size) {
        $s = $doc.Styles.Add($name, 1)
        $s.BaseStyle = ''
        $s.Font.Name = $font; $s.Font.NameAscii = $font; $s.Font.NameOther = $font; Set-FarEast $s.Font $font
        $s.Font.Size = $size; $s.Font.Bold = 0; $s.Font.Color = 0
        $pf = $s.ParagraphFormat
        $pf.SpaceBefore = 0; $pf.SpaceAfter = 0; $pf.LeftIndent = 0; $pf.RightIndent = 0; $pf.FirstLineIndent = 0
        $pf.LineSpacingRule = 0; $pf.Alignment = 0
        $pf.WidowControl = -1; $pf.KeepWithNext = 0; $pf.KeepTogether = 0; $pf.PageBreakBefore = 0
        try { $pf.DisableLineHeightGrid = -1 } catch { }
        try { $pf.AutoAdjustRightIndent = 0 } catch { }
        return $s
    }
    $sBody = New-Style 'CP Body' $BodyFont $BodyPt
    $sBody.ParagraphFormat.Alignment = 3; $sBody.ParagraphFormat.FirstLineIndent = $BodyPt
    $sBody.ParagraphFormat.SpaceAfter = 2
    if ($LinePt -gt 0) { $sBody.ParagraphFormat.LineSpacingRule = 4; $sBody.ParagraphFormat.LineSpacing = $LinePt }
    else { $sBody.ParagraphFormat.LineSpacingRule = 5; $sBody.ParagraphFormat.LineSpacing = 12 * $LineMult }
    $sTitle = New-Style 'CP Title' $SansFont 16; $sTitle.Font.Bold = -1; $sTitle.ParagraphFormat.SpaceAfter = 3
    $sSub = New-Style 'CP Sub' $SansFont 10.5; $sSub.Font.Color = $GRAY; $sSub.ParagraphFormat.SpaceAfter = 2
    $sInfo = New-Style 'CP Info' $SansFont 8.5; $sInfo.Font.Color = $LGRAY; $sInfo.ParagraphFormat.SpaceAfter = 8
    $sAbs = New-Style 'CP Abstract' $BodyFont ($BodyPt - 1); $sAbs.ParagraphFormat.Alignment = 3
    $sAbs.ParagraphFormat.LeftIndent = Cm 0.25; $sAbs.ParagraphFormat.RightIndent = Cm 0.25
    $sAbs.ParagraphFormat.LineSpacingRule = 5; $sAbs.ParagraphFormat.LineSpacing = 12 * ($LineMult - 0.05)
    $sAbs.ParagraphFormat.Shading.BackgroundPatternColor = $SHADE
    $sH1 = New-Style 'CP H1' $SansFont ($BodyPt + 1); $sH1.Font.Bold = -1; $sH1.ParagraphFormat.SpaceBefore = 8; $sH1.ParagraphFormat.SpaceAfter = 3
    $sFig = New-Style 'CP Figure' $SansFont 8; $sFig.ParagraphFormat.Alignment = 1; $sFig.ParagraphFormat.SpaceBefore = 4; $sFig.ParagraphFormat.SpaceAfter = 2
    $sFcap = New-Style 'CP FigCaption' $SansFont 8.5; $sFcap.ParagraphFormat.Alignment = 1; $sFcap.ParagraphFormat.SpaceAfter = 8
    $sTcap = New-Style 'CP TabCaption' $SansFont 8.5; $sTcap.ParagraphFormat.Alignment = 1; $sTcap.ParagraphFormat.SpaceBefore = 6; $sTcap.ParagraphFormat.SpaceAfter = 3
    $sCell = New-Style 'CP Cell' $SansFont 8.5; $sCell.ParagraphFormat.Alignment = 1
    $sNote = New-Style 'CP TabNote' $SansFont 7.5; $sNote.Font.Color = $GRAY; $sNote.ParagraphFormat.SpaceBefore = 2; $sNote.ParagraphFormat.SpaceAfter = 8
    $sNote.ParagraphFormat.Alignment = 3
    $sCode = New-Style 'CP Code' $MonoFont 8.5; $sCode.ParagraphFormat.LeftIndent = Cm 0.4
    $sRef = New-Style 'CP Ref' $BodyFont 8.5; $sRef.ParagraphFormat.LeftIndent = Cm 0.6; $sRef.ParagraphFormat.FirstLineIndent = - (Cm 0.6)
    $sRef.ParagraphFormat.SpaceAfter = 1; $sRef.ParagraphFormat.LineSpacingRule = 5; $sRef.ParagraphFormat.LineSpacing = 12 * 1.1
    $sRef.ParagraphFormat.Alignment = 0
    if ($AsciiFont -ne '') { foreach ($s in @($sBody, $sAbs, $sRef)) { $s.Font.NameAscii = $AsciiFont; $s.Font.NameOther = $AsciiFont } }

    $sel = $wd.Selection
    $marks = New-Object System.Collections.Generic.List[object]   # (label, range start) for the layout log

    function Put-Text([string]$t, [string]$style) {
        # writes one paragraph, `code` spans in the mono font, then a paragraph mark
        $sel.Style = $doc.Styles.Item($style)
        $parts = $t -split '`'
        for ($i = 0; $i -lt $parts.Count; $i++) {
            if ($parts[$i] -eq '') { continue }
            if ($i % 2 -eq 1) { $sel.Font.Name = $MonoFont; $sel.Font.Size = [Math]::Max(7.5, $doc.Styles.Item($style).Font.Size - 0.5) }
            $sel.TypeText($parts[$i])
            if ($i % 2 -eq 1) { $sel.Font.Reset() }
        }
        $sel.TypeParagraph()
    }

    $first = $true
    foreach ($it in $items) {
        $start = $sel.Range.Start
        switch ($it.k) {
            'title' { Put-Text $it.t 'CP Title' }
            'sub' { Put-Text $it.t 'CP Sub' }
            'info' { Put-Text $it.t 'CP Info' }
            'abstract' { Put-Text $it.t 'CP Abstract' }
            'h1' { Put-Text $it.t 'CP H1' }
            'p' { Put-Text $it.t 'CP Body' }
            'ref' { Put-Text $it.t 'CP Ref' }
            'refs' { Put-Text $it.t 'CP H1' }
            'figcap' { Put-Text $it.t 'CP FigCaption' }
            'tabcap' { Put-Text $it.t 'CP TabCaption' }
            'tabnote' { Put-Text $it.t 'CP TabNote' }
            'pagebreak' { $sel.InsertBreak(7) }
            'code' {
                foreach ($c in $it.t) { $sel.Style = $doc.Styles.Item('CP Code'); $sel.TypeText($c); $sel.TypeParagraph() }
            }
            'fig' {
                $a = $it.t -split '\|'; $p = $a[0].Trim(); $wcm = 16.0; if ($a.Count -gt 1) { $wcm = [double]$a[1].Trim() }
                if (-not [IO.Path]::IsPathRooted($p)) { $p = Join-Path $Base $p }
                if (-not (Test-Path -LiteralPath $p)) { throw ('figure not found: ' + $p) }
                $sel.Style = $doc.Styles.Item('CP Figure')
                $shp = $sel.InlineShapes.AddPicture($p, $false, $true)
                $shp.LockAspectRatio = -1; $h0 = $shp.Height; $w0 = $shp.Width
                $shp.Width = Cm $wcm; $shp.Height = $h0 * (Cm $wcm) / $w0
                $sel.TypeParagraph()
                Log ('figure {0}: {1} x {2} cm' -f (Split-Path -Leaf $p), (ToCm $shp.Width), (ToCm $shp.Height))
            }
            'table' {
                $a = $it.t -split '\|'; $p = $a[0].Trim()
                if (-not [IO.Path]::IsPathRooted($p)) { $p = Join-Path $Base $p }
                $rows = @([IO.File]::ReadAllLines($p, [Text.Encoding]::UTF8) | Where-Object { $_.Trim() -ne '' -and -not $_.StartsWith('@') })
                $cells = @($rows | ForEach-Object { , ($_ -split "`t") })
                $nr = $cells.Count; $nc = ($cells | ForEach-Object { $_.Count } | Measure-Object -Maximum).Maximum
                $sel.Style = $doc.Styles.Item('CP Cell')
                $tbl = $doc.Tables.Add($sel.Range, $nr, $nc)
                $tbl.Range.Style = $doc.Styles.Item('CP Cell')
                $tbl.Borders.Enable = 0
                $tbl.TopPadding = 1; $tbl.BottomPadding = 1; $tbl.LeftPadding = Cm 0.1; $tbl.RightPadding = Cm 0.1
                $tbl.Rows.Alignment = 1
                if ($a.Count -gt 1) { $ws = @($a[1].Split(',') | ForEach-Object { [double]$_.Trim() }) } else { $ws = @(); for ($j = 0; $j -lt $nc; $j++) { $ws += (ToCm $textW) / $nc } }
                for ($j = 1; $j -le $nc; $j++) { $tbl.Columns.Item($j).Width = Cm $ws[$j - 1] }
                for ($i = 1; $i -le $nr; $i++) {
                    for ($j = 1; $j -le $nc; $j++) {
                        $v = ''; if ($j -le $cells[$i - 1].Count) { $v = $cells[$i - 1][$j - 1] }
                        $c = $tbl.Cell($i, $j); $c.Range.Text = $v
                        $c.VerticalAlignment = 1
                        if ($i -eq 1) { $c.Range.Font.Bold = -1 }
                        if ($j -eq 1) { $c.Range.ParagraphFormat.Alignment = 0; $c.Range.Font.Name = $MonoFont; $c.Range.Font.NameFarEast = $SansFont }
                    }
                }
                $tbl.Rows.Item(1).Range.Font.Name = $SansFont
                $bt = $tbl.Borders.Item(-1); $bt.LineStyle = 1; $bt.LineWidth = 8
                $bb = $tbl.Borders.Item(-3); $bb.LineStyle = 1; $bb.LineWidth = 8
                $bh = $tbl.Rows.Item(1).Borders.Item(-3); $bh.LineStyle = 1; $bh.LineWidth = 4
                $tbl.Rows.Item(1).HeadingFormat = -1
                $sel.EndKey(6) | Out-Null
                Log ('table {0}: {1} rows x {2} cols' -f (Split-Path -Leaf $p), $nr, $nc)
            }
        }
        $marks.Add(@{ k = $it.k; t = $it.t; s = $start; e = $sel.Range.Start })
    }
    # remove the empty last paragraph left by TypeParagraph
    $lastP = $doc.Paragraphs.Item($doc.Paragraphs.Count)
    if ($lastP.Range.Text.Trim() -eq '') { try { $lastP.Range.Delete() | Out-Null } catch { } }

    # page numbers in the footer, centered
    $ft = $doc.Sections.Item(1).Footers.Item(1)
    $null = $ft.PageNumbers.Add(1, $true)
    $ft.Range.Font.Name = $SansFont; $ft.Range.Font.Size = 8

    $doc.SaveAs2($Out, 16)
    Log ('saved: ' + $Out)

    # ---------- layout log ----------
    $win = $doc.ActiveWindow; $win.View.Type = 3
    $doc.Repaginate()
    $pages = [int]$doc.ComputeStatistics(2)
    Log ('pages: {0}' -f $pages)
    $topM = $ps.TopMargin; $avail = $ps.PageHeight - $ps.TopMargin - $ps.BottomMargin
    Log ('text area: {0} x {1} cm' -f (ToCm $textW), (ToCm $avail))
    $bodyChars = 0; $refChars = 0
    foreach ($m in $marks) {
        if ($m.k -eq 'pagebreak') { continue }
        $r0 = $doc.Range($m.s, $m.s); $pg = $r0.Information(3); $y = $r0.Information(6)
        $rEnd = $doc.Range([Math]::Max($m.s, $m.e - 1), [Math]::Max($m.s, $m.e - 1)); $pg2 = $rEnd.Information(3); $y2 = $rEnd.Information(6)
        $txt = $m.t; if ($m.k -eq 'code') { $txt = ($m.t -join ' / ') }
        $n = 0; if ($m.k -in @('p', 'abstract', 'h1')) { $n = $txt.Length; $bodyChars += $n }
        if ($m.k -eq 'ref') { $refChars += $txt.Length }
        $lab = $txt; if ($lab.Length -gt 40) { $lab = $lab.Substring(0, 40) + '...' }
        Log ('p{0} {1,5:N1}cm -> p{2} {3,5:N1}cm  {4,-8} {5,5}  {6}' -f $pg, (ToCm ($y - $topM)), $pg2, (ToCm ($y2 - $topM)), $m.k, $n, $lab)
    }
    Log ('chars (body+abstract+headings, with spaces): {0}; references: {1}' -f $bodyChars, $refChars)
    $endR = $doc.Range($doc.Content.End - 1, $doc.Content.End - 1)
    Log ('document ends on page {0} at {1} cm of {2} cm' -f $endR.Information(3), (ToCm ($endR.Information(6) - $topM)), (ToCm $avail))

    # ---------- page images ----------
    $pane = $win.Panes.Item(1)
    $wIn = $ps.PageWidth / 72.0; $hIn = $ps.PageHeight / 72.0
    Get-ChildItem -LiteralPath $outDir -Filter ($PagePrefix + '*.png') -ErrorAction SilentlyContinue | Where-Object { $_.Name -match ('^' + $PagePrefix + '\d+\.png$') } | Remove-Item -Force
    for ($i = 1; $i -le $pages; $i++) {
        $null = $wd.Selection.GoTo(1, 1, $i)
        $page = $null
        for ($k = 0; $k -lt 10 -and -not $page; $k++) { try { $page = $pane.Pages.Item($i) } catch { Start-Sleep -Milliseconds 300 } }
        if (-not $page) { Log ('page image {0}: failed' -f $i); continue }
        $bits = [byte[]]$page.EnhMetaFileBits
        $ms = New-Object IO.MemoryStream(, $bits)
        $mf = New-Object Drawing.Imaging.Metafile($ms)
        $bw = [int]($wIn * $Dpi); $bh = [int]($hIn * $Dpi)
        $bmp = New-Object Drawing.Bitmap($bw, $bh)
        $g = [Drawing.Graphics]::FromImage($bmp)
        $g.Clear([Drawing.Color]::White)
        $g.InterpolationMode = [Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
        $g.DrawImage($mf, 0, 0, $bw, $bh)
        $g.Dispose()
        $png = Join-Path $outDir ('{0}{1}.png' -f $PagePrefix, $i)
        $bmp.Save($png, [Drawing.Imaging.ImageFormat]::Png)
        $bmp.Dispose(); $mf.Dispose(); $ms.Dispose()
        Log ('page image: {0}' -f (Split-Path -Leaf $png))
    }
    $doc.Close($false)
}
catch {
    Log ('error at line {0}: {1} | {2}' -f $_.InvocationInfo.ScriptLineNumber, $_.Exception.Message, $_.InvocationInfo.Line.Trim())
    throw
}
finally {
    Log ('word: ' + (Stop-MyWord $wd $wdPid))
    Save-Log
}
Write-Output ('done: pages {0}' -f $pages)
