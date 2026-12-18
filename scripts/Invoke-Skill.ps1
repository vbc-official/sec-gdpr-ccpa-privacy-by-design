<#
.SYNOPSIS
PowerShell runner for standalone skill repository sec-gdpr-ccpa-privacy-by-design.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/sec-gdpr-ccpa-privacy-by-design'
)

$ErrorActionPreference = 'Stop'
$SkillId = '166'
$SkillSlug = 'sec-gdpr-ccpa-privacy-by-design'
$RepoUrl = 'https://github.com/vbc-official/sec-gdpr-ccpa-privacy-by-design.git'

$RequiredInputs = @(
    @{ Field = 'Data Inventory / ROPA'; Detail = 'List of PII tables, fields, third-party processors (analytics, CRM, email), and storage locations.' },
    @{ Field = 'Legal Basis & Jurisdictions'; Detail = 'Applicable regimes (GDPR, UK GDPR, CCPA/CPRA) and lawful bases (contract, consent, legal obligation).' },
    @{ Field = 'Retention Schedule'; Detail = 'Required retention windows for active accounts, financial/tax records, and security logs.' },
    @{ Field = 'Identity Verification Flow'; Detail = 'How DSAR export and deletion requests authenticate the requester.' }
)
$Checklist = @(
    'PII Data Map covering primary DBs, caches, warehouses, logs, and third-party processors.',
    'Consent-gated script loader honoring GDPR opt-in and CCPA GPC signals.',
    'Automated DSAR JSON/CSV export and cascading erasure pipeline.',
    'Scheduled data-retention purge jobs and DSAR audit log.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Engineering GDPR and CCPA Data Minimization, Consent, and Deletion'
            Category = 'Cybersecurity & AppSec'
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
