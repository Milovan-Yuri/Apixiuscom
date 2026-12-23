<?php
// Apixius – fonctions communes aux formulaires (contact, inscription).
// Chaque demande est ENREGISTRÉE dans data/*.csv (à récupérer par FTP) ET envoyée par e-mail.

// ---------- Réglages des e-mails ----------
const DESTINATAIRE  = 'contact@apixius.com';  // reçoit chaque nouvelle demande
const COPIE         = 'admin@apixius.com';    // reçoit une copie de chaque demande ('' pour désactiver)
const EXPEDITEUR    = 'contact@apixius.com';  // adresse d'envoi (doit être sur le domaine apixius.com)
const NOM_EXPEDITEUR = 'Apixius';
const CONFIRMATION  = true;                    // envoie un accusé de réception au visiteur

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

// Encode un texte pour un en-tête d'e-mail (accents).
function entete_utf8(string $texte): string {
    return '=?UTF-8?B?' . base64_encode($texte) . '?=';
}

function envoyer(string $a, string $sujet, string $corps, string $repondre_a, string $copie = ''): bool {
    $entetes = [
        'From: ' . entete_utf8(NOM_EXPEDITEUR) . ' <' . EXPEDITEUR . '>',
        'Reply-To: ' . $repondre_a,
        'Content-Type: text/plain; charset=UTF-8',
        'Content-Transfer-Encoding: 8bit',
        'MIME-Version: 1.0',
    ];
    if ($copie !== '') $entetes[] = 'Cc: ' . $copie;
    // -f : adresse de retour des erreurs, sur le domaine (meilleure délivrabilité chez OVH)
    return @mail($a, entete_utf8($sujet), $corps, implode("\r\n", $entetes), '-f' . EXPEDITEUR);
}

// Prévient l'équipe Apixius (contact@ + copie admin@).
function envoyer_mail(string $sujet, array $ligne, string $repondre_a): bool {
    $corps = "Nouvelle demande depuis apixius.com\n\n";
    foreach ($ligne as $k => $v) $corps .= ucfirst($k) . " : " . ($v === '' ? '—' : $v) . "\n";
    return envoyer(DESTINATAIRE, $sujet, $corps, $repondre_a, COPIE);
}

// Accusé de réception envoyé au visiteur.
function envoyer_confirmation(string $email, string $prenom, string $objet, string $suite): void {
    if (!CONFIRMATION) return;
    $bonjour = $prenom !== '' ? "Bonjour $prenom," : 'Bonjour,';
    $corps = "$bonjour\n\n"
           . "Merci pour votre $objet. Nous l'avons bien reçue.\n"
           . "$suite\n\n"
           . "Pour toute question, répondez simplement à cet e-mail.\n\n"
           . "À très bientôt,\n"
           . "L'équipe Apixius\n"
           . "https://apixius.com\n";
    envoyer($email, "Nous avons bien reçu votre $objet – Apixius", $corps, DESTINATAIRE);
}
