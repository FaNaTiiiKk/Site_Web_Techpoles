<?php
$resultat = "";
$erreur = "";

if ($_SERVER["REQUEST_METHOD"] === "POST") {
    $ip = trim($_POST["ip"] ?? "");

    if ($ip !== "127.0.0.1" && $ip !== "localhost") {
        $erreur = "Cible non autorisee. Utilisez 127.0.0.1 ou localhost.";
    } else {
        $commande = "python ../app-python/scan_ports.py " . escapeshellarg($ip);
        $resultat = shell_exec($commande . " 2>&1");
    }
}
?>
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>Scanner TechPôle</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <div class="container">
        <h1>Scanner de Ports - TechPôle</h1>
        
        <form method="POST">
            <label>Adresse IP ou domaine :</label>
            <input type="text" name="ip" value="127.0.0.1" required>
            <button type="submit">Scanner</button>
        </form>

        <?php if ($erreur): ?>
            <p class="erreur"><?php echo htmlspecialchars($erreur); ?></p>
        <?php endif; ?>

        <?php if ($resultat): ?>
            <h2>Résultat du scan</h2>
            <pre><?php echo htmlspecialchars($resultat); ?></pre>
        <?php endif; ?>
    </div>
</body>
</html>