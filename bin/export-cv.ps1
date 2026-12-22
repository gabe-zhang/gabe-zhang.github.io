param(
    [Parameter(Mandatory = $true)]
    [string]$SourceDocx,

    [Parameter(Mandatory = $true)]
    [string]$OutputPdf
)

$ErrorActionPreference = 'Stop'
$scratch = Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString())
$scratchDocx = Join-Path $scratch 'CV.docx'
$scratchPdf = Join-Path $scratch 'CV.pdf'
$word = $null
$document = $null

if ([IO.Path]::GetExtension($SourceDocx) -ne '.docx' -or
    [IO.Path]::GetExtension($OutputPdf) -ne '.pdf') {
    throw 'Provide a .docx source and a .pdf output.'
}

try {
    New-Item -ItemType Directory -Path $scratch | Out-Null
    Copy-Item -LiteralPath $SourceDocx -Destination $scratchDocx

    $word = New-Object -ComObject Word.Application
    $word.DisplayAlerts = 0
    $word.AutomationSecurity = 3  # Disable macros during automation.
    Write-Output 'Opening the staged CV in Microsoft Word.'
    $document = $word.Documents.OpenNoRepairDialog($scratchDocx, $false, $true)
    Write-Output 'Exporting the staged CV to PDF.'
    $document.ExportAsFixedFormat($scratchPdf, 17)  # PDF
    Copy-Item -LiteralPath $scratchPdf -Destination $OutputPdf
}
finally {
    try {
        if ($null -ne $document) {
            $document.Close(0)
        }
    }
    finally {
        try {
            if ($null -ne $word) {
                $word.Quit(0)
            }
        }
        finally {
            if (Test-Path -LiteralPath $scratch) {
                Remove-Item -LiteralPath $scratch -Recurse
            }
        }
    }
}
