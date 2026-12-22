<?php
// Apixius – fonctions communes aux formulaires (contact, inscription).
// Chaque demande est ENREGISTRÉE dans data/*.csv (à récupérer par FTP) ET envoyée par e-mail.

const DESTINATAIRE = 'contact@apixius.com';   // adresse qui reçoit les demandes
const EXPEDITEUR   = 'contact@apixius.com';   // adresse d'envoi (doit être sur le domaine apixius.com)

header('Content-Type: application/json; charset=utf-8');

function reponse(bool $ok, string $error = '', int $code = 200): void {
    http_response_code($code);
    echo json_encode(['ok' => $ok, 'error' => $error]);
    exit;
}

function verifier_requete(): void {
    if ($_SERVER['REQUEST_METHOD'] !== 'POST') reponse(false, 'Méthode non autorisée', 405);
    if (!empty($_POST['site_web'])) reponse(true); // piège anti-robots
}

// Valeur nettoyée : retours à la ligne supprimés (anti-injection d'en-têtes), longueur limitée.
function champ(string $nom, int $max = 200, bool $multiligne = false): string {
    $v = $_POST[$nom] ?? '';
    if (is_array($v)) $v = implode(', ', array_map('strval', $v));
    $v = trim((string)$v);
    if (!$multiligne) $v = str_replace(["\r", "\n"], ' ', $v);
    return mb_substr($v, 0, $max);
}

// Ajoute une ligne au fichier CSV data/<nom>.csv (créé avec ses en-têtes au premier envoi).
function enregistrer(string $nom, array $ligne): bool {
    $dossier = dirname(__DIR__) . '/data';
    if (!is_dir($dossier) && !mkdir($dossier, 0750, true)) return false;
    $chemin = "$dossier/$nom.csv";
    $f = fopen($chemin, 'a');
    if (!$f || !flock($f, LOCK_EX)) return false;
    clearstatcache(true, $chemin);
    if (filesize($chemin) === 0) {
        fwrite($f, "\xEF\xBB\xBF"); // pour qu'Excel lise bien les accents
        fputcsv($f, array_keys($ligne), ';', '"', '');
    }
    // Les cellules commençant par = + - @ sont neutralisées (sécurité Excel).
    $valeurs = array_map(fn($v) => preg_match('/^[=+\-@]/', (string)$v) ? "'" . $v : $v, array_values($ligne));
    $ok = fputcsv($f, $valeurs, ';', '"', '') !== false;
    flock($f, LOCK_UN);
    fclose($f);
    return $ok;
}

function envoyer_mail(string $sujet, array $ligne, string $repondre_a): bool {
    $corps = "Nouvelle demande depuis apixius.com\n\n";
    foreach ($ligne as $k => $v) $corps .= ucfirst($k) . " : " . ($v === '' ? '—' : $v) . "\n";
    $entetes = implode("\r\n", [
        'From: Site Apixius <' . EXPEDITEUR . '>',
        'Reply-To: ' . $repondre_a,
        'Content-Type: text/plain; charset=UTF-8',
        'MIME-Version: 1.0',
    ]);
    return @mail(DESTINATAIRE, '=?UTF-8?B?' . base64_encode($sujet) . '?=', $corps, $entetes);
}
