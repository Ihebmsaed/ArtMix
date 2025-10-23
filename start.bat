@echo off
REM Script de démarrage rapide pour ArtMix (Windows)
REM Ce script automatise les tâches courantes de développement

echo ========================================
echo     ARTMIX - Script de demarrage
echo ========================================
echo.

REM Vérification de Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERREUR] Python n'est pas installe ou n'est pas dans le PATH
    pause
    exit /b 1
)

echo [OK] Python detecte
echo.

REM Menu
echo Que voulez-vous faire ?
echo.
echo 1. Installer les dependances
echo 2. Creer/Appliquer les migrations
echo 3. Creer un super-utilisateur
echo 4. Remplir la base avec des donnees de test
echo 5. Lancer le serveur de developpement
echo 6. Tout faire (installation complete)
echo 7. Quitter
echo.

set /p choice="Votre choix (1-7): "

if "%choice%"=="1" goto install
if "%choice%"=="2" goto migrate
if "%choice%"=="3" goto superuser
if "%choice%"=="4" goto seed
if "%choice%"=="5" goto runserver
if "%choice%"=="6" goto all
if "%choice%"=="7" goto end
goto menu

:install
echo.
echo [1/1] Installation des dependances...
pip install -r requirements.txt
echo.
echo [OK] Dependances installees !
pause
goto menu

:migrate
echo.
echo [1/2] Creation des migrations...
python manage.py makemigrations
echo.
echo [2/2] Application des migrations...
python manage.py migrate
echo.
echo [OK] Base de donnees mise a jour !
pause
goto menu

:superuser
echo.
echo Creation d'un super-utilisateur...
python manage.py createsuperuser
echo.
echo [OK] Super-utilisateur cree !
pause
goto menu

:seed
echo.
echo Remplissage de la base de donnees...
python manage.py shell < seed_data.py
echo.
echo [OK] Donnees de test ajoutees !
pause
goto menu

:runserver
echo.
echo ========================================
echo  Demarrage du serveur de developpement
echo ========================================
echo.
echo Le site sera accessible a: http://127.0.0.1:8000
echo Admin: http://127.0.0.1:8000/admin
echo.
echo Appuyez sur Ctrl+C pour arreter le serveur
echo.
python manage.py runserver
goto menu

:all
echo.
echo ========================================
echo   INSTALLATION COMPLETE D'ARTMIX
echo ========================================
echo.
echo [1/5] Installation des dependances...
pip install -r requirements.txt
echo.
echo [2/5] Creation des migrations...
python manage.py makemigrations
echo.
echo [3/5] Application des migrations...
python manage.py migrate
echo.
echo [4/5] Creation des dossiers media...
if not exist "media" mkdir media
if not exist "media\profiles" mkdir media\profiles
if not exist "media\artworks" mkdir media\artworks
if not exist "media\customizations" mkdir media\customizations
echo.
echo [5/5] Collecte des fichiers statiques...
python manage.py collectstatic --noinput
echo.
echo ========================================
echo   INSTALLATION TERMINEE !
echo ========================================
echo.
echo Voulez-vous remplir la base avec des donnees de test ? (O/N)
set /p seed_choice="Votre choix: "
if /i "%seed_choice%"=="O" (
    echo.
    echo Remplissage de la base de donnees...
    python manage.py shell < seed_data.py
)
echo.
echo Voulez-vous creer un super-utilisateur ? (O/N)
set /p su_choice="Votre choix: "
if /i "%su_choice%"=="O" (
    echo.
    python manage.py createsuperuser
)
echo.
echo ========================================
echo   PRET A DEMARRER !
echo ========================================
echo.
echo Lancez le serveur avec: python manage.py runserver
echo Ou relancez ce script et choisissez l'option 5
echo.
pause
goto menu

:end
echo.
echo Au revoir !
exit /b 0

:menu
echo.
goto start
