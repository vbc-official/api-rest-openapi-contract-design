<#
.SYNOPSIS
PowerShell runner for standalone skill repository api-rest-openapi-contract-design.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/api-rest-openapi-contract-design'
)

$ErrorActionPreference = 'Stop'
$SkillId = '026'
$SkillSlug = 'api-rest-openapi-contract-design'
$RepoUrl = 'https://github.com/vbc-official/api-rest-openapi-contract-design.git'

$RequiredInputs = @(
    @{ Field = 'Domain Entities'; Detail = 'Core business nouns, relationships, lifecycle states, and ownership boundaries.' },
    @{ Field = 'Consumer Profiles'; Detail = 'Target clients (web SPA, mobile apps, third-party webhooks, internal services) and latency budgets.' },
    @{ Field = 'Versioning Strategy'; Detail = 'URI path (/v1/), header-based, or date-based versioning policy and deprecation window.' },
    @{ Field = 'Auth & Security Scheme'; Detail = 'Bearer JWT, OAuth2 scopes, or API key requirements per endpoint.' }
)
$Checklist = @(
    'Valid, linted openapi.yaml (OpenAPI 3.1.0) with zero Spectral errors.',
    'Shared error, pagination, and timestamp (ISO 8601 UTC) component definitions.',
    'CI breaking-change check configured using oasdiff or equivalent.',
    'Generated client types or server validation middleware verified by contract tests.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'RESTful API Design and OpenAPI 3.1 Contract-First Specs'
            Category = 'Backend & API Architecture'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
