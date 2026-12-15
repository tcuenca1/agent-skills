<#
.SYNOPSIS
    Convierte uno o varios archivos .docx a .pdf usando Microsoft Word COM (fidelidad 100%).
.EXAMPLE
    .\exportar_pdf.ps1 -Archivos "Informe_AD1.docx","Informe_AD2.docx" -CarpetaDestino "C:\Entregas"
#>
param(
    [Parameter(Mandatory = $true)]
    [string[]]$Archivos,
    [string]$CarpetaDestino = ""
)

$ErrorActionPreference = "Stop"
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0

try {
    if ($CarpetaDestino -and -not (Test-Path -LiteralPath $CarpetaDestino)) {
        New-Item -ItemType Directory -Path $CarpetaDestino -Force | Out-Null
    }
    foreach ($ruta in $Archivos) {
        $fullDocx = (Resolve-Path -LiteralPath $ruta).Path
        $pdfLocal = [System.IO.Path]::ChangeExtension($fullDocx, ".pdf")
        Write-Host "Exportando: $fullDocx"
        $doc = $word.Documents.Open($fullDocx, $false, $true)
        try {
            $doc.ExportAsFixedFormat($pdfLocal, 17)
        } finally {
            $doc.Close($false)
        }
        if ($CarpetaDestino) {
            Copy-Item -LiteralPath $pdfLocal -Destination $CarpetaDestino -Force
            Write-Host "  -> Copiado a: $CarpetaDestino"
        }
    }
} finally {
    $word.Quit()
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($word) | Out-Null
}
