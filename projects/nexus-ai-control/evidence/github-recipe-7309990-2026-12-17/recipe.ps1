& {
    $ErrorActionPreference = 'Stop'
    $demoDirectory = Join-Path (Get-Location) 'nexus-procurement-demo-7309990'
    if (Test-Path -LiteralPath $demoDirectory) {
        throw 'Demo destination already exists. Choose a new empty destination.'
    }
    git clone https://github.com/shah-hussain-bangash/nexus-ai-control.git $demoDirectory
    if ($LASTEXITCODE -ne 0) { throw 'Clone failed; setup stopped.' }
    Push-Location -LiteralPath $demoDirectory
    try {
        git checkout --detach 7309990cb39bea01586ea3fa5651871504814d56
        if ($LASTEXITCODE -ne 0) { throw 'Checkout failed; setup stopped.' }
        powershell.exe -NoProfile -Command {
            $ErrorActionPreference = 'Stop'
            Get-ChildItem Env: | Where-Object {
                $_.Name -like 'NEXUS_*' -or $_.Name -like 'PIP_*' -or
                $_.Name -like 'NPM_CONFIG_*' -or
                $_.Name -in @('PYTHONPATH', 'PYTHONHOME', 'NODE_OPTIONS')
            } | ForEach-Object { Remove-Item -LiteralPath ('Env:' + $_.Name) }
            if ((Test-Path -LiteralPath '.venv') -or
                (Test-Path -LiteralPath 'backend/.env') -or
                (Test-Path -LiteralPath 'backend/data')) {
                throw 'Existing demo environment/state found; setup stopped.'
            }
            py -3.14 -m venv .venv
            if ($LASTEXITCODE -ne 0) { throw 'Virtual environment creation failed.' }
            $demoCache = Join-Path (Resolve-Path '.venv') 'demo-bootstrap'
            New-Item -ItemType Directory -Path $demoCache | Out-Null
            $env:PIP_CONFIG_FILE = 'NUL'
            $env:PIP_INDEX_URL = 'https://pypi.org/simple'
            $env:PIP_CACHE_DIR = Join-Path $demoCache 'pip-cache'
            $env:PIP_DISABLE_PIP_VERSION_CHECK = '1'
            $env:NPM_CONFIG_CACHE = Join-Path $demoCache 'npm-cache'
            $env:NPM_CONFIG_USERCONFIG = Join-Path $demoCache 'npm-user.rc'
            $env:NPM_CONFIG_GLOBALCONFIG = Join-Path $demoCache 'npm-global.rc'
            $env:NPM_CONFIG_REGISTRY = 'https://registry.npmjs.org'
            $env:NODE_OPTIONS = '--max-old-space-size=1536'
            New-Item -ItemType File -Path $env:NPM_CONFIG_USERCONFIG | Out-Null
            New-Item -ItemType File -Path $env:NPM_CONFIG_GLOBALCONFIG | Out-Null
            npm.cmd run setup
            if ($LASTEXITCODE -ne 0) { throw 'Setup failed; launcher not started.' }
            Push-Location -LiteralPath 'backend'
            try { & ../.venv/Scripts/python.exe -m nexus.local --port 0 }
            finally { Pop-Location }
        }
    }
    finally { Pop-Location }
}
