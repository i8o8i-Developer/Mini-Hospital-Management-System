# Database Setup Script for Hospital Management System
# Run This Script After Installing PostgreSQL

Write-Host "Hospital Management System - Database Setup Script" -ForegroundColor Green
Write-Host "==================================================" -ForegroundColor Green
Write-Host "This Script Will:" -ForegroundColor Cyan
Write-Host "  1. Auto-Detect PostgreSQL Installation (Versions 13-18)" -ForegroundColor White
Write-Host "  2. Check And Start PostgreSQL Service" -ForegroundColor White
Write-Host "  3. Create Database And User With Proper Permissions" -ForegroundColor White
Write-Host "  4. Test Connection And Verify Setup" -ForegroundColor White
Write-Host ""

# Check If PostgreSQL Is Installed
$pgService = Get-Service postgresql* -ErrorAction SilentlyContinue
if (-not $pgService) {
    Write-Host "ERROR: PostgreSQL Service Not Found. Please Install PostgreSQL First." -ForegroundColor Red
    Write-Host "Download From: https://www.postgresql.org/download/windows/" -ForegroundColor Yellow
    exit 1
}

Write-Host "Found PostgreSQL Service: $($pgService.Name)" -ForegroundColor Yellow

# Check if service is running
if ($pgService.Status -ne "Running") {
    Write-Host "PostgreSQL Service Is Not Running. Starting It..." -ForegroundColor Yellow
    try {
        Start-Service $pgService.Name
        Start-Sleep -Seconds 3  # Wait for service to start
        Write-Host "PostgreSQL Service Started Successfully." -ForegroundColor Green
    } catch {
        Write-Host "ERROR: Could Not Start PostgreSQL Service. Please Start It Manually." -ForegroundColor Red
        Write-Host "Run: Start-Service $($pgService.Name)" -ForegroundColor Yellow
        exit 1
    }
}

# Find PostgreSQL Installation Path
$possiblePaths = @(
    "C:\Program Files\PostgreSQL\18\bin\psql.exe",
    "C:\Program Files\PostgreSQL\17\bin\psql.exe",
    "C:\Program Files\PostgreSQL\16\bin\psql.exe",
    "C:\Program Files\PostgreSQL\15\bin\psql.exe",
    "C:\Program Files\PostgreSQL\14\bin\psql.exe",
    "C:\Program Files\PostgreSQL\13\bin\psql.exe",
    "C:\Program Files (x86)\PostgreSQL\18\bin\psql.exe",
    "C:\Program Files (x86)\PostgreSQL\17\bin\psql.exe",
    "C:\Program Files (x86)\PostgreSQL\16\bin\psql.exe",
    "C:\Program Files (x86)\PostgreSQL\15\bin\psql.exe",
    "C:\Program Files (x86)\PostgreSQL\14\bin\psql.exe",
    "C:\Program Files (x86)\PostgreSQL\13\bin\psql.exe"
)

$psqlPath = $null
foreach ($path in $possiblePaths) {
    if (Test-Path $path) {
        $psqlPath = $path
        break
    }
}

# If not found in standard locations, try PATH
if (-not $psqlPath) {
    try {
        $psqlCommand = Get-Command psql -ErrorAction Stop
        $psqlPath = $psqlCommand.Source
        Write-Host "Found psql.exe In PATH: $psqlPath" -ForegroundColor Green
    } catch {
        # Continue to error message
    }
}

if (-not $psqlPath) {
    Write-Host "ERROR: Could Not Find psql.exe. Please Ensure PostgreSQL Is Properly Installed." -ForegroundColor Red
    Write-Host "Common Installation Paths Checked:" -ForegroundColor Yellow
    $possiblePaths | ForEach-Object { Write-Host "  - $_" -ForegroundColor Gray }
    Write-Host "`nAlternative Solutions:" -ForegroundColor Cyan
    Write-Host "1. Add PostgreSQL bin directory to your PATH environment variable" -ForegroundColor White
    Write-Host "2. Or run psql manually from your PostgreSQL installation directory" -ForegroundColor White
    exit 1
}

Write-Host "Found psql.exe At: $psqlPath" -ForegroundColor Green

# Get Database Password from User
$dbPassword = Read-Host "Enter your PostgreSQL superuser (Postgres) Password" -AsSecureString
$dbPasswordPlain = [Runtime.InteropServices.Marshal]::PtrToStringAuto([Runtime.InteropServices.Marshal]::SecureStringToBSTR($dbPassword))

# Create Database Setup SQL
$sqlScript = @"
-- Hospital Management System Database Setup
-- Run This Script As PostgreSQL superuser

-- Create Database
CREATE DATABASE hospital_management
    WITH OWNER = postgres
    ENCODING = 'UTF8'
    LC_COLLATE = 'English_United States.1252'
    LC_CTYPE = 'English_United States.1252'
    TEMPLATE = template0;

-- Create Application User (Optional But Recommended)
CREATE USER hms_user WITH PASSWORD 'HMS@admin1608';

-- Grant Permissions
GRANT ALL PRIVILEGES ON DATABASE hospital_management TO hms_user;
GRANT ALL PRIVILEGES ON DATABASE hospital_management TO postgres;
ALTER USER hms_user CREATEDB;

-- Set Connection Limit and Other Settings
ALTER DATABASE hospital_management SET default_transaction_isolation = 'read committed';
"@

# Save SQL Script to Temporary File
$sqlFile = "$env:TEMP\Hms_db_Setup.sql"
$sqlScript | Out-File -FilePath $sqlFile -Encoding ASCII

Write-Host "SQL Setup Script Created At: $sqlFile" -ForegroundColor Cyan

# Execute SQL Script
Write-Host "Executing Database Setup..." -ForegroundColor Yellow

try {
    $env:PGPASSWORD = $dbPasswordPlain

    # First, check if database already exists
    $checkDbResult = & $psqlPath -U postgres -h localhost -l -t 2>$null | Select-String "hospital_management"
    if ($checkDbResult) {
        Write-Host "Database 'hospital_management' Already Exists." -ForegroundColor Yellow
        $recreate = Read-Host "Do You Want To Drop And Recreate It? (y/N)"
        if ($recreate -eq 'y' -or $recreate -eq 'Y') {
            Write-Host "Dropping Existing Database..." -ForegroundColor Yellow
            & $psqlPath -U postgres -h localhost -c "DROP DATABASE IF EXISTS hospital_management;" 2>&1 | ForEach-Object { Write-Host $_ }
        } else {
            Write-Host "Using Existing Database. Skipping Creation." -ForegroundColor Green
            # Skip to testing connection
            Write-Host "Testing Database Connection..." -ForegroundColor Yellow
            $testOutput = & $psqlPath -U postgres -d hospital_management -h localhost -c "SELECT version();" 2>&1

            if ($LASTEXITCODE -eq 0) {
                Write-Host "Database Connection Test Successful!" -ForegroundColor Green
                Write-Host "`nNext steps:" -ForegroundColor Cyan
                Write-Host "1. Update your .env file with Database Credentials" -ForegroundColor White
                Write-Host "2. Run: python manage.py migrate" -ForegroundColor White
                Write-Host "3. Run: python manage.py createsuperuser" -ForegroundColor White
                Write-Host "4. Start The Application: python manage.py runserver" -ForegroundColor White
            } else {
                Write-Host "ERROR: Cannot Connect To Existing Database!" -ForegroundColor Red
                $testOutput | ForEach-Object { Write-Host $_ -ForegroundColor Red }
                exit 1
            }
            exit 0
        }
    }

    # Execute SQL script and capture output
    $sqlOutput = & $psqlPath -U postgres -h localhost -f $sqlFile 2>&1
    $sqlOutput | ForEach-Object { Write-Host $_ }

    # Check for errors in output
    $hasErrors = $sqlOutput | Where-Object { $_ -match "ERROR:" }

    if ($LASTEXITCODE -eq 0 -and -not $hasErrors) {
        Write-Host ""  
        Write-Host "================================================" -ForegroundColor Green
        Write-Host "  DATABASE SETUP COMPLETED SUCCESSFULLY!" -ForegroundColor Green
        Write-Host "================================================" -ForegroundColor Green
        Write-Host ""
        Write-Host "Database Configuration:" -ForegroundColor Cyan
        Write-Host "  • Database Name: hospital_management" -ForegroundColor White
        Write-Host "  • Database User: hms_user (Or postgres)" -ForegroundColor White
        Write-Host "  • Host: localhost" -ForegroundColor White
        Write-Host "  • Port: 5432" -ForegroundColor White
        Write-Host ""
        Write-Host "Next Steps:" -ForegroundColor Yellow
        Write-Host "  1. Update Your .env File With Database Credentials:" -ForegroundColor White
        Write-Host "     DB_NAME=hospital_management" -ForegroundColor Gray
        Write-Host "     DB_USER=postgres" -ForegroundColor Gray
        Write-Host "     DB_PASSWORD=<Your_Postgres_Password>" -ForegroundColor Gray
        Write-Host "     DB_HOST=localhost" -ForegroundColor Gray
        Write-Host "     DB_PORT=5432" -ForegroundColor Gray
        Write-Host ""
        Write-Host "  2. Run Django Migrations:" -ForegroundColor White
        Write-Host "     .\.venv\Scripts\Activate" -ForegroundColor Gray
        Write-Host "     python manage.py makemigrations" -ForegroundColor Gray
        Write-Host "     python manage.py migrate" -ForegroundColor Gray
        Write-Host ""
        Write-Host "  3. Create Django Superuser:" -ForegroundColor White
        Write-Host "     python manage.py createsuperuser" -ForegroundColor Gray
        Write-Host ""
        Write-Host "  4. Install And Start Serverless Email Service:" -ForegroundColor White
        Write-Host "     cd ServerlessEmailService" -ForegroundColor Gray
        Write-Host "     npm install" -ForegroundColor Gray
        Write-Host "     npm start" -ForegroundColor Gray
        Write-Host ""
        Write-Host "  5. Start Django Development Server:" -ForegroundColor White
        Write-Host "     python manage.py runserver" -ForegroundColor Gray
        Write-Host ""
        Write-Host "For Detailed Instructions, See SETUP.md" -ForegroundColor Cyan
        Write-Host ""

        # Test connection
        Write-Host "Testing Database Connection..." -ForegroundColor Yellow
        $testOutput = & $psqlPath -U postgres -d hospital_management -h localhost -c "SELECT version();" 2>&1

        if ($LASTEXITCODE -eq 0) {
            Write-Host "Database Connection Test Successful!" -ForegroundColor Green
            Write-Host "`nNext steps:" -ForegroundColor Cyan
            Write-Host "1. Update your .env file with Database Credentials" -ForegroundColor White
            Write-Host "2. Run: python manage.py migrate" -ForegroundColor White
            Write-Host "3. Run: python manage.py createsuperuser" -ForegroundColor White
            Write-Host "4. Start The Application: python manage.py runserver" -ForegroundColor White
        } else {
            Write-Host "ERROR: Database Connection Test Failed!" -ForegroundColor Red
            Write-Host "The database may not have been created properly." -ForegroundColor Red
            $testOutput | ForEach-Object { Write-Host $_ -ForegroundColor Red }
            exit 1
        }

    } else {
        Write-Host "Database Setup Failed Due To SQL Errors." -ForegroundColor Red
        Write-Host "Please Check The Error Messages Above." -ForegroundColor Red
        Write-Host "`nTroubleshooting:" -ForegroundColor Yellow
        Write-Host "1. Make Sure PostgreSQL Is Running" -ForegroundColor Gray
        Write-Host "2. Verify Your Password Is Correct" -ForegroundColor Gray
        Write-Host "3. Check If Another Process Is Using Port 5432" -ForegroundColor Gray
        Write-Host "4. Try Running Commands Manually:" -ForegroundColor Gray
        Write-Host "   psql -U postgres -h localhost -c 'CREATE DATABASE hospital_management;'" -ForegroundColor Gray
        exit 1
    }
} catch {
    Write-Host "Error Executing Database Setup: $($_.Exception.Message)" -ForegroundColor Red
} finally {
    # Clean up
    Remove-Item $sqlFile -ErrorAction SilentlyContinue
    Remove-Item Env:PGPASSWORD -ErrorAction SilentlyContinue
}

Write-Host "`nScript Completed." -ForegroundColor Green