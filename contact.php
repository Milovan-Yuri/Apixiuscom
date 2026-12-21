<?php
// Apixius – envoi du formulaire de contact par e-mail (hébergement OVH, PHP).
// À régler : l'adresse qui reçoit les demandes, et l'expéditeur (une adresse de votre domaine).
const DESTINATAIRE = 'contact@apixius.com';
const EXPEDITEUR   = 'noreply@apixius.com';

header('Content-Type: application/json; charset=utf-8');

function reponse(bool $ok, string $error = '', int $code = 200): void {
    http_response_code($code);
    echo json_encode(['ok' => $ok, 'error' => $error]);
    exit;
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') reponse(false, 'Méthode non autorisée', 405);

// Piège anti-robots : ce champ caché doit rester vide.
if (!empty($_POST['site_web'])) reponse(true);

// Nettoie une valeur : supprime les retours à la ligne (anti-injection d'en-têtes) et limite la longueur.
function champ(string $nom, int $max = 200, bool $multiligne = false): string {
    $v = trim((string)($_POST[$nom] ?? ''));
    if (!$multiligne) $v = str_replace(["\r", "\n"], ' ', $v);
    return mb_substr($v, 0, $max);
}

$nom           = champ('nom');
$etablissement = champ('etablissement');
$email         = champ('email');
$telephone     = champ('telephone', 40);
$activite      = champ('activite');
$pack          = champ('pack', 40);
$demande       = champ('demande', 40);
$message       = champ('message', 5000, true);

if ($nom === '' || $etablissement === '' || $telephone === '' || !filter_var($email, FILTER_VALIDATE_EMAIL) || empty($_POST['consentement'])) {
    reponse(false, 'Champs obligatoires manquants ou e-mail invalide', 422);
}

$sujet = "Nouvelle demande ($demande) – $etablissement";
$corps = "Nouvelle demande depuis apixius.com\n\n"
       . "Demande : $demande\n"
       . "Nom : $nom\n"
       . "Établissement : $etablissement\n"
       . "Activité : $activite\n"
       . "Pack : " . ($pack ?: 'non précisé') . "\n"
       . "E-mail : $email\n"
       . "Téléphone : $telephone\n\n"
       . "Message :\n$message\n";

$entetes = implode("\r\n", [
    'From: Site Apixius <' . EXPEDITEUR . '>',
    'Reply-To: ' . $email,
    'Content-Type: text/plain; charset=UTF-8',
    'MIME-Version: 1.0',
]);

$ok = mail(DESTINATAIRE, '=?UTF-8?B?' . base64_encode($sujet) . '?=', $corps, $entetes);
$ok ? reponse(true) : reponse(false, "L'e-mail n'a pas pu être envoyé", 500);
