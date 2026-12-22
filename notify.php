<?php
// Apixius – inscriptions « Me prévenir » de la page Coming soon.
// Les e-mails sont enregistrés dans data/inscrits.csv (dossier protégé, lisible seulement par FTP).
header('Content-Type: application/json; charset=utf-8');

function reponse(bool $ok, string $error = '', int $code = 200): void {
    http_response_code($code);
    echo json_encode(['ok' => $ok, 'error' => $error]);
    exit;
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') reponse(false, 'Méthode non autorisée', 405);
if (!empty($_POST['site_web'])) reponse(true); // piège anti-robots

$email = trim((string)($_POST['email'] ?? ''));
if (!filter_var($email, FILTER_VALIDATE_EMAIL) || strlen($email) > 200) reponse(false, 'E-mail invalide', 422);

$dossier = __DIR__ . '/data';
$fichier = $dossier . '/inscrits.csv';
if (!is_dir($dossier) && !mkdir($dossier, 0750, true)) reponse(false, 'Erreur serveur', 500);

$f = fopen($fichier, 'c+');
if (!$f || !flock($f, LOCK_EX)) reponse(false, 'Erreur serveur', 500);

// Évite les doublons
$deja = false;
while (($ligne = fgetcsv($f, 0, ';', '"', '')) !== false) {
    if (isset($ligne[1]) && strcasecmp($ligne[1], $email) === 0) { $deja = true; break; }
}
if (!$deja) {
    fseek($f, 0, SEEK_END);
    if (ftell($f) === 0) fputcsv($f, ['date', 'email'], ';', '"', '');
    fputcsv($f, [date('Y-m-d H:i'), $email], ';', '"', '');
}
flock($f, LOCK_UN);
fclose($f);
reponse(true);
