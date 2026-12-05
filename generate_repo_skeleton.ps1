# ============================================================
# MuJoCo BalanceBot Academy
# Repository Skeleton Generator
#
# Safe to run multiple times.
# Creates missing folders and files only.
# ============================================================

Write-Host ""
Write-Host "MuJoCo BalanceBot Academy Skeleton Generator" -ForegroundColor Cyan
Write-Host ""

$folders = @(

    "docs",

    "docs\getting_started",
    "docs\curriculum",
    "docs\architecture",
    "docs\student_guide",

    "stages",

    "stages\stage_01_foundations",
    "stages\stage_01_foundations\lessons",
    "stages\stage_01_foundations\exercises",
    "stages\stage_01_foundations\projects",

    "stages\stage_02_control_theory",
    "stages\stage_02_control_theory\lessons",
    "stages\stage_02_control_theory\exercises",
    "stages\stage_02_control_theory\projects",

    "stages\stage_03_digital_twin",
    "stages\stage_04_reinforcement_learning",
    "stages\stage_05_sim_to_real",
    "stages\stage_06_capstone",

    "models",
    "models\foundations",
    "models\control_theory",
    "models\balance_bot",
    "models\balance_bot\meshes",

    "src",
    "src\simulations",
    "src\controllers",
    "src\envs",
    "src\training",
    "src\deployment",
    "src\utils",

    "scripts",

    "tests",

    "hardware",
    "hardware\wiring",

    "notebooks",

    "assets",
    "assets\images",
    "assets\diagrams",
    "assets\screenshots",

    "logs",
    "logs\training",
    "logs\experiments",
    "logs\deployments"
)

foreach ($folder in $folders)
{
    if (-not (Test-Path $folder))
    {
        New-Item `
            -ItemType Directory `
            -Path $folder `
            -Force | Out-Null

        Write-Host "Created $folder"
    }
}

function New-PlaceholderFile
{
    param(
        [string]$Path,
        [string]$Content
    )

    if (-not (Test-Path $Path))
    {
        Set-Content `
            -Path $Path `
            -Value $Content

        Write-Host "Created $Path"
    }
}

# ============================================================
# Root Files
# ============================================================

New-PlaceholderFile `
    "README.md" `
"# MuJoCo BalanceBot Academy"

New-PlaceholderFile `
    "COURSE.md" `
"# Course Guide"

New-PlaceholderFile `
    "SETUP.md" `
"# Setup Guide"

New-PlaceholderFile `
    "ROADMAP.md" `
"# Roadmap"

New-PlaceholderFile `
    "CHANGELOG.md" `
"# Changelog"

New-PlaceholderFile `
    "CONTRIBUTING.md" `
"# Contributing"

New-PlaceholderFile `
    ".gitignore" `
@"
.venv/
__pycache__/
*.pyc
.vscode/
logs/
"@

# ============================================================
# Docs
# ============================================================

$docs = @(
"docs\getting_started\welcome.md",
"docs\getting_started\setup_windows.md",
"docs\getting_started\setup_linux.md",
"docs\getting_started\setup_macos.md",
"docs\getting_started\setup_vscode.md",
"docs\getting_started\environment_management.md",
"docs\getting_started\installation_verification.md",
"docs\getting_started\platform_troubleshooting.md",
"docs\getting_started\troubleshooting.md",

"docs\curriculum\course_overview.md",
"docs\curriculum\stage_01_foundations.md",
"docs\curriculum\stage_02_control_theory.md",
"docs\curriculum\stage_03_digital_twin.md",
"docs\curriculum\stage_04_reinforcement_learning.md",
"docs\curriculum\stage_05_sim_to_real.md",
"docs\curriculum\stage_06_capstone.md",

"docs\architecture\academy_architecture.md",
"docs\architecture\mujoco_architecture.md",
"docs\architecture\control_theory.md",
"docs\architecture\digital_twin.md",
"docs\architecture\reinforcement_learning.md",
"docs\architecture\sim_to_real.md",

"docs\student_guide\journal_template.md",
"docs\student_guide\milestone_reviews.md",
"docs\student_guide\grading_rubric.md",
"docs\student_guide\project_checklists.md"
)

foreach ($doc in $docs)
{
    New-PlaceholderFile `
        $doc `
        "# $(Split-Path $doc -LeafBase)"
}

# ============================================================
# Stage Files
# ============================================================

$stageFiles = @(
"stages\stage_01_foundations\README.md",
"stages\stage_01_foundations\CHECKLIST.md",
"stages\stage_01_foundations\NOTES.md",

"stages\stage_02_control_theory\README.md",
"stages\stage_02_control_theory\CHECKLIST.md",
"stages\stage_02_control_theory\NOTES.md"
)

foreach ($file in $stageFiles)
{
    New-PlaceholderFile `
        $file `
        "# $(Split-Path $file -LeafBase)"
}

# ============================================================
# Models
# ============================================================

$modelFiles = @(
"models\foundations\falling_box.xml",
"models\foundations\rolling_ball.xml",
"models\foundations\pendulum.xml",
"models\foundations\double_pendulum.xml",

"models\control_theory\cartpole.xml",

"models\balance_bot\balance_bot.xml",
"models\balance_bot\sensors.xml",
"models\balance_bot\actuators.xml"
)

foreach ($model in $modelFiles)
{
    New-PlaceholderFile `
        $model `
        "<mujoco></mujoco>"
}

# ============================================================
# Scripts
# ============================================================

$scriptFiles = @(
"scripts\verify_environment.py",
"scripts\verify_mujoco_smoke_test.py",
"scripts\verify_mujoco_viewer.py",
"scripts\academy_doctor.py"
)

foreach ($script in $scriptFiles)
{
    New-PlaceholderFile `
        $script `
        "# Placeholder"
}

# ============================================================
# Tests
# ============================================================

$testFiles = @(
"tests\test_pid.py",
"tests\test_lqr.py",
"tests\test_balance_bot_env.py",
"tests\test_mujoco_models.py"
)

foreach ($test in $testFiles)
{
    New-PlaceholderFile `
        $test `
        "# Placeholder"
}

Write-Host ""
Write-Host "Repository skeleton generation complete." `
    -ForegroundColor Green
Write-Host ""