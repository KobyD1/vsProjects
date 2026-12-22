@echo off
setlocal

set "SOURCE_NAME=%~1"
set "TARGET_NAME=%~2"
set "SOURCE_FILE=%~dp0%SOURCE_NAME%"
set "TARGET_FILE=%~dp0%TARGET_NAME%"

if "%SOURCE_NAME%"=="" goto :missing_args
if "%TARGET_NAME%"=="" goto :missing_args

if not exist "%SOURCE_FILE%" (
    echo Error: Source file not found: "%SOURCE_FILE%"
    exit /b 1
)

if exist "%TARGET_FILE%" (
    del /q "%TARGET_FILE%"
    if errorlevel 1 (
        echo Error: Failed to delete existing target file: "%TARGET_FILE%"
        exit /b 1
    )
)

copy /y "%SOURCE_FILE%" "%TARGET_FILE%" >nul
if errorlevel 1 (
    echo Error: Failed to copy "%SOURCE_NAME%" to "%TARGET_NAME%".
    exit /b 1
)

echo Copied "%SOURCE_NAME%" to "%TARGET_NAME%" successfully.
endlocal
exit /b 0

:missing_args
echo Error: Missing argument(s). Usage: %~nx0 source_file.txt target_file.txt
endlocal
exit /b 1
