# PowerShell script pour lancer une grille de 8 runs (Windows PowerShell)
# Usage: powershell -ExecutionPolicy Bypass -File scripts\run_grid.ps1

$imgsz_values = @(320, 640)
$epochs_values = @(3, 5)
$lr_values = @(0.01, 0.001)

# On combine les 3 listes -> 2 x 2 x 2 = 8 runs
foreach ($img in $imgsz_values) {
    foreach ($ep in $epochs_values) {
        foreach ($lr in $lr_values) {
            $run_name = "img${img}_e${ep}_lr${([string]$lr -replace '\\.', '_')}"
            Write-Host "Lancement run: $run_name (img=$img, epochs=$ep, lr=$lr)"
            # Exécute le script d'entraînement (mode package recommandé)
            & python -m src.train_cv --epochs $ep --imgsz $img --lr $lr --exp-name cv_yolo_tiny --run-name $run_name
            Start-Sleep -Seconds 1
        }
    }
}

Write-Host "Tous les runs de la grille ont été lancés. Surveillez l'UI MLflow à http://localhost:5000"