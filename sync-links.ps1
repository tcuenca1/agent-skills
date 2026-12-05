<#
.SYNOPSIS
    Sincroniza las skills de ./skills hacia las carpetas de skills de tus agentes locales
    usando Directory Junctions (no requiere permisos de administrador en Windows).
#>

param(
    [string[]]$TargetDirs = @(
        (Join-Path $env:USERPROFILE ".agents\skills"),
        (Join-Path $env:USERPROFILE ".claude\skills"),
        (Join-Path $env:USERPROFILE ".gemini\config\skills")
    )
)

$ErrorActionPreference = "Stop"
$skillsSource = Join-Path $PSScriptRoot "skills"

if (-not (Test-Path $skillsSource)) {
    throw "No se encontró la carpeta de origen: $skillsSource"
}

$skillFolders = Get-ChildItem -Path $skillsSource -Directory

foreach ($targetBase in $TargetDirs) {
    if (-not (Test-Path $targetBase)) {
        New-Item -ItemType Directory -Path $targetBase -Force | Out-Null
    }
    Write-Host "`nSincronizando hacia: $targetBase" -ForegroundColor Cyan

    foreach ($skill in $skillFolders) {
        $dest = Join-Path $targetBase $skill.Name
        $src  = $skill.FullName

        if (Test-Path $dest) {
            $item = Get-Item -Path $dest -Force
            $isReparse = [bool]($item.Attributes -band [IO.FileAttributes]::ReparsePoint)

            if ($isReparse -and ($item.Target -contains $src -or $item.LinkTarget -eq $src)) {
                Write-Host "  [OK] $($skill.Name) (ya enlazada)" -ForegroundColor Green
                continue
            }

            if ($isReparse) {
                # Quita symlink/junction antiguo de forma segura (sin borrar el destino real)
                cmd /c "rmdir `"$dest`"" | Out-Null
            } else {
                # Si es una carpeta física antigua ya consolidada, la reemplaza por el enlace
                Remove-Item -Path $dest -Recurse -Force
            }
        }

        New-Item -ItemType Junction -Path $dest -Target $src | Out-Null
        Write-Host "  [LINK] $($skill.Name) -> $src" -ForegroundColor Yellow
    }
}

Write-Host "`nSincronización de skills completada ($($skillFolders.Count) skills)." -ForegroundColor Green

# Sincronizar instrucciones globales (HardLink: funciona sin permisos de administrador)
$globalSrc = Join-Path $PSScriptRoot "global\AGENTS.md"
if (Test-Path $globalSrc) {
    $globalTargets = @(
        (Join-Path $env:USERPROFILE ".claude\CLAUDE.md"),
        (Join-Path $env:USERPROFILE ".gemini\GEMINI.md"),
        (Join-Path $env:USERPROFILE ".agents\AGENTS.md")
    )
    Write-Host "`nSincronizando instrucciones globales:" -ForegroundColor Cyan
    foreach ($gt in $globalTargets) {
        $parent = Split-Path $gt -Parent
        if (-not (Test-Path $parent)) {
            New-Item -ItemType Directory -Path $parent -Force | Out-Null
        }
        if (Test-Path $gt) {
            Remove-Item -Path $gt -Force
        }
        New-Item -ItemType HardLink -Path $gt -Target $globalSrc | Out-Null
        Write-Host "  [HARDLINK] $gt -> $globalSrc" -ForegroundColor Yellow
    }
}
